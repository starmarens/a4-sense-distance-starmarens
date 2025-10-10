"""
Rush the robot to a wall, stop at the required distance
"""

#Right motor pins
#in1 = 9, in2 = 11, PWM = 10

#left motor pins
#in1 = 15, in2 = 13, PWM = 14

# standby pin = 12

#sensor trigger pin = 1
#sensor echo pin = 2
#RGB led pin = 5,6,7

from machine import Pin
from picozero import DistanceSensor
from dual_motor_driver import DualMotorDriver
from time import sleep

motor = DualMotorDriver(right_ids = (9, 11, 10), left_ids= (15, 13, 14), stby_id=12)
sensor = DistanceSensor(trigger= 1, echo = 2)
red = Pin(5, mode= Pin.OUT )
green = Pin(6, mode= Pin.OUT)
blue = Pin(7, mode= Pin.OUT)
ran1 = 0
ran2 = 0

def turn_off_leds():
    red.off
    blue.off
    green.off

def LED(color):
   turn_off_leds()
   match color:
        case 'red':
            red.on
        case 'blue':
            blue.on
        case 'green':
            green.on
        case 'on':
            red.on
            blue.on
            green.on

        
def wall_detection_check():
    dist = sensor.distance
    if dist != None:
        for i in range(10):
            LED('on')
            print("LEDs on")
            sleep(1/5)
            LED('off')
            print("LEDs off")
            
def drive_backwards():
    motor.linear_backward(1)
    LED('blue')

def drive_forward():
    motor.linear_forward(1)
    LED('green')

def Desired_range(DesiredRange):
    CurrentRange = sensor.distance
    isWallInRange = (CurrentRange == DesiredRange)
    if isWallInRange:
        LED('red')

    return isWallInRange
        
wall_detection_check()



while True:
    drive_forward()
    if Desired_range(.25):
        sleep(1)
        drive_backwards()
        ran1 = ran1 + 1
    if Desired_range(1):
        sleep(1)
        drive_forward()
        ran2 = ran2 + 1
    if Desired_range(.5) and ran2 == 1 and ran1 == 2:
        LED('red')
        break



    
   
        
        

        

       
   
   
   
        
        