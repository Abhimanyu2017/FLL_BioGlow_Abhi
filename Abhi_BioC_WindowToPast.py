from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

# Initialize drive motors
left_wheel = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_wheel = Motor(Port.B)

# Initialize arm motors (Port C = right, Port D = left)
right_arm = Motor(Port.D)
left_arm = Motor(Port.C)

# Helper functions (defaults to 500 speed unless you pass a custom speed)
def move_right_arm(angle, speed=500, wait=True):
    right_arm.run_angle(speed, angle, wait=wait)

def move_left_arm(angle, speed=500, wait=True):
    left_arm.run_angle(speed, angle, wait=wait)

drive_base = DriveBase(left_wheel, right_wheel, wheel_diameter=60, axle_track=120)

# 1. Wait briefly so the hub is completely still during startup calibration
wait(200)

# 2. Enable the gyro and reset the target angle to 0
drive_base.use_gyro(True)
hub.imu.reset_heading(0)

# 3. Use smooth acceleration so wheels don't skid when starting
drive_base.settings(
    straight_speed=400,
    straight_acceleration=400,
    turn_rate=200,
    turn_acceleration=250
)
#____________________________________________________________________________________
#to go straight use drive_base.straight
#to turn use drive_base.turn
#to use motor use move_right_arm(90) or move_left_arm(90)
#drive_base.straight(200)
#drive_base.turn(90)
#drive_base.settings(straight_speed=600, straight_acceleration=600)
#drive_base.straight(300)
#drive_base.settings(straight_speed=400, straight_acceleration=400)
#drive_base.straight(200)
drive_base.turn(23)
drive_base.straight(615)
move_left_arm(-147)
drive_base.straight(26)
move_left_arm(50, speed=25,)
move_left_arm(-150,speed=45,)
drive_base.straight(-90)
drive_base.turn(55)
drive_base.turn(-50)
drive_base.straight(-380)
drive_base.turn(-35)