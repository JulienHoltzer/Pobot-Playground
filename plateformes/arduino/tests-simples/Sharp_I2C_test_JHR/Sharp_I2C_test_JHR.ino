#include <Wire.h>

void setup() 
{  
  Serial.begin(9600);  // start serial for output
  Wire.begin(); // initialisation I2C
  //
  Wire.beginTransmission(2);
  Wire.write(0x41);
  Wire.write('2');
  Wire.endTransmission();
  //
  Wire.beginTransmission(2);
  Wire.write(0x41);
  Wire.write('E');
  Wire.endTransmission();
  //
} 


void loop()
{
  Wire.beginTransmission(0x02);
  Wire.write(0x53);
  Wire.endTransmission();
  Wire.requestFrom(0x02, 1);
  if( Wire.available() ) {
    byte b = Wire.read();
    Serial.print(b); 
  }
  Serial.println();
  //
  delay(100);

}
