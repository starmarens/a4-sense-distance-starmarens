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


def LED(color):
    red = Pin(5, mode= Pin.OUT )
    green = Pin(6, mode= Pin.OUT)
    blue = Pin(7, mode= Pin.OUT)
    if color == 'red':
        red.on
    if color == 'blue':
        blue.on
    if color == 'green':
        green.on
    if color == 'off':
        red.off
        blue.off
        green.off
    else:
        red.off
        blue.off
        green.off
        
        
def wall_detection_check(sensor):
    dist = sensor.distance
    if distance != None:
        for i in range(10):
            LED('red')
            LED('blue')
            LED('green')
            print("LEDs on")
            sleep(1/5)
            LED('off')
            print("LEDs off")
        
        
wall_detection_check(sensor)   



while True:
    distance = sensor.distance
# move the robot forward until it reaches a certain distance
    motor.linear_forward(1)
    if distance == .25:
        LED('RED')
        

        

       
   
   
   
        
        