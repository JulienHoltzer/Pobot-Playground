#!/usr/bin/env python3
"""Vérifie que des projets AVR (Makefile WinAVR / AVRlib) compilent encore.

Le script lit le Makefile de chaque projet (MCU, F_CPU, SRC, CPPSRC, SRCDIR,
EXTRAINCDIRS…), compile chaque source avec avr-gcc puis fait l'édition de liens.
Il n'exécute pas le Makefile : les anciens Makefile WinAVR appellent des outils
Windows et incluent $(AVRLIB)/make/avrproj_make.

Usage :
    python3 outils/verifier-avr.py [--strict] CHEMIN_AVRLIB DOSSIER [DOSSIER...]

CHEMIN_AVRLIB : copie de la Procyon AVRlib de Pascal Stang, par exemple
https://github.com/kcozens/avrlib-2014 (version qui compile avec avr-gcc récent).
Avec --strict, le code de sortie vaut 1 si un projet échoue (utilisé par la CI).
"""
import os
import re
import subprocess
import sys
import tempfile


# Avertissements devenus des erreurs dans GCC 14 : on les active aussi avec
# les compilateurs plus anciens pour obtenir le même résultat partout.
ERREURS_GCC14 = ["-Werror=implicit-function-declaration", "-Werror=implicit-int",
                 "-Werror=incompatible-pointer-types", "-Werror=int-conversion"]


def lire_makefile(chemin, avrlib):
    """Retourne les variables du Makefile et une fonction d'expansion $(VAR)."""
    texte = open(chemin, encoding="latin-1").read().replace("\\\n", " ")
    variables = {"AVRLIB": avrlib}
    for ligne in texte.splitlines():
        ligne = ligne.split("#")[0]
        m = re.match(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*(\+|:|\?)?=\s*(.*)$", ligne)
        if not m:
            continue
        nom, op, valeur = m.group(1), m.group(2), m.group(3).strip()
        if nom == "AVRLIB":
            continue
        if op == "+":
            variables[nom] = variables.get(nom, "") + " " + valeur
        elif op == "?" and nom in variables:
            pass
        else:
            variables[nom] = valeur

    def expanser(s, profondeur=0):
        if profondeur > 10:
            return s
        return re.sub(r"\$[\(\{](\w+)[\)\}]",
                      lambda m: expanser(variables.get(m.group(1), ""), profondeur + 1), s)

    return variables, expanser


def verifier(dossier, avrlib):
    makefiles = [f for f in os.listdir(dossier) if f.lower() == "makefile"]
    if not makefiles:
        return False, "pas de Makefile"
    v, ex = lire_makefile(os.path.join(dossier, makefiles[0]), avrlib)
    mcu = (ex(v.get("MCU", "")) or ex(v.get("MCU_TARGET", ""))).strip()
    fcpu = ex(v.get("F_CPU", "")).strip()
    srcdir = ex(v.get("SRCDIR", ""))
    sources = [srcdir + s for s in ex(v.get("SRC", "")).split()]
    sources += [srcdir + s for s in ex(v.get("CPPSRC", "")).split()]
    if not sources:  # Makefile de démonstration avr-libc : OBJ = main.o
        sources = [o[:-2] + ".c" for o in ex(v.get("OBJ", "")).split()]
    sources = [s for s in sources if s.strip() and not s.endswith("/")]
    if not mcu or not sources:
        return False, "Makefile non reconnu"

    includes = [".", srcdir or ".", avrlib, avrlib + "/conf"]
    includes += ex(v.get("EXTRAINCDIRS", "")).split()
    includes += re.findall(r"-I\s*(\S+)", ex(v.get("CINCS", "")))
    options = ["-I" + i for i in includes]
    if fcpu:
        options.append("-DF_CPU=%sUL" % fcpu.rstrip("UL"))

    sortie = tempfile.mkdtemp()
    objets, erreurs = [], []
    for src in sources:
        cpp = src.endswith(".cpp")
        obj = os.path.join(sortie, os.path.basename(src) + ".o")
        cmd = ["avr-g++" if cpp else "avr-gcc", "-mmcu=" + mcu, "-Os", "-Wall"]
        cmd += ["-fno-common"]  # comportement par défaut depuis GCC 10
        cmd += [] if cpp else ["-std=gnu99"] + ERREURS_GCC14
        cmd += ["-c", src, "-o", obj] + options
        r = subprocess.run(cmd, cwd=dossier, capture_output=True, text=True)
        if r.returncode:
            erreurs.append(r.stderr)
        else:
            objets.append(obj)
    if not erreurs:
        r = subprocess.run(["avr-gcc", "-mmcu=" + mcu, "-o", os.path.join(sortie, "a.elf")]
                           + objets + ["-lm"], cwd=dossier, capture_output=True, text=True)
        if r.returncode:
            erreurs.append(r.stderr)
    if erreurs:
        lignes = [l for l in "\n".join(erreurs).splitlines()
                  if "error" in l or "undefined" in l or "multiple" in l]
        return False, "ÉCHEC (%s)\n    %s" % (mcu, "\n    ".join(lignes[:8]))
    return True, "OK (%s)" % mcu


def main(args):
    strict = "--strict" in args
    args = [a for a in args if a != "--strict"]
    if len(args) < 2:
        print(__doc__)
        return 2
    avrlib = os.path.abspath(args[0])
    echecs = 0
    for dossier in args[1:]:
        ok, message = verifier(dossier, avrlib)
        echecs += not ok
        print("%s -> %s" % (dossier, message))
    print("\n%d projet(s) vérifié(s), %d échec(s)" % (len(args) - 1, echecs))
    return 1 if (strict and echecs) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
