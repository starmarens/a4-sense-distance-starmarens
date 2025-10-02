"""
Rush the robot to a wall, stop at the required distance
"""

#Right motor pins
#in1 = 9, in2 = 11, PWM = 10

#left motor pins
#in1 = 15, in2 = 13, PWM = 14

# standby pin = 12

from machine import Pin
from picozero import DistanceSensor
from dual_motor_driver import DualMotorDriver
from time import sleep

motor = DualMotorDriver(right_ids = )