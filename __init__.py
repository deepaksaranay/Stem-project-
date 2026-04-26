"""
STEM Engineering Project — Source Package
"""

from .robotics import RobotController
from .sensors import (
    TemperatureSensor,
    HumiditySensor,
    DistanceSensor,
    Accelerometer,
    Gyroscope,
    SensorHub,
)
from .data_analysis import DataAnalyzer
from .advanced_robotics import RoboticArm, PathPlanner, VisionSystem
from .utils import setup_logging, load_config, save_config

__all__ = [
    "RobotController",
    "TemperatureSensor",
    "HumiditySensor",
    "DistanceSensor",
    "Accelerometer",
    "Gyroscope",
    "SensorHub",
    "DataAnalyzer",
    "RoboticArm",
    "PathPlanner",
    "VisionSystem",
    "setup_logging",
    "load_config",
    "save_config",
]

__version__ = "1.0.0"
__author__ = "STEM Engineering Team"
