from enum import Enum
import platform

class JoystickButtons(Enum):
    if platform.system() == "Windows":
        A = 0
        B = 1
        X = 2
        Y = 3
        LT = 4
        RT = 5
        BACK = 6
        START = 7
        LSTCIK = 8
        RSTCIK = 9
        XBOX = 10
        
    else:
        A = 0
        B = 1
        X = 2
        Y = 3
        LT = 4
        RT = 5
        BACK = 6
        START = 7
        XBOX = 8
        LSTCIK = 9
        RSTCIK = 10

class JoystickHats(Enum):
    DPADRIGHT = 13
    DPADLEFT = 14
    DPADUP = 11
    DPADDOWN = 12

class JoystickAxes(Enum):
    LEFTVERTICAL = 0
    LEFTHORIZONTAL = 1
    RIGHTVERTICAL = 2
    RIGHTHORIZONTAL = 3
    TRIGGERS = 4

class ROVActions(Enum):
    Disarm = 0
    Arm = 1
    ManualMode = 2
    StabilizeMode = 3
    DepthHoldMode = 4
    GripperA = 5
    GripperB = 6
    ServoUp = 7
    ServoDown = 8

class GUIControllerButtonActions(Enum):
    NONE = 0
    GRIPPER_A = 1
    GRIPPER_B = 2
    ROTATE_GRIPPER = 3
    ARM_DISARM = 4
    ARM = 5
    DISARM = 6
    MANUAL_MODE = 7
    STABILIZE_MODE = 8
    DEPTH_HOLD_MODE = 9
    SERVO_UP = 10
    SERVO_DOWN = 11
    GAIN_INCREASE = 12
    GAIN_DECREASE = 13
    SCROLL_CAMERA_FORWARD = 14
    SCROLL_CAMERA_BACKWARD = 15

class GUIControllerMovementActions(Enum):
    NONE = 0
    THROTTLE = 1
    YAW = 2
    FORWARD = 3
    LATERAL = 4
    
