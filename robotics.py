"""
robotics.py - Robot Controller Module
STEM Engineering Project
"""

import time
import math
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class RobotController:
    """
    Main robot controller class for managing robot movement,
    LED control, and status tracking.
    """

    def __init__(self, name: str = "Robot_01", max_speed: float = 100.0):
        self.name = name
        self.max_speed = max_speed
        self.position = {"x": 0.0, "y": 0.0}
        self.angle = 0.0
        self.speed = 0.0
        self.is_moving = False
        self.battery_level = 100.0
        self.led_color = {"r": 0, "g": 0, "b": 0}
        self.led_brightness = 100
        self.movement_history = []
        self.created_at = datetime.now().isoformat()
        logger.info(f"RobotController '{self.name}' initialized with max_speed={self.max_speed}")

    def move_forward(self, distance: float, speed: float = None) -> dict:
        """Move the robot forward by a given distance."""
        speed = self._validate_speed(speed)
        duration = distance / speed if speed > 0 else 0

        # Update position based on current angle
        rad = math.radians(self.angle)
        self.position["x"] += distance * math.cos(rad)
        self.position["y"] += distance * math.sin(rad)

        self.is_moving = True
        self.speed = speed
        self._drain_battery(distance)

        record = {
            "action": "move_forward",
            "distance": distance,
            "speed": speed,
            "duration": round(duration, 2),
            "timestamp": datetime.now().isoformat()
        }
        self.movement_history.append(record)
        logger.info(f"Moved forward {distance} units at speed {speed}")
        self.is_moving = False
        return record

    def move_backward(self, distance: float, speed: float = None) -> dict:
        """Move the robot backward by a given distance."""
        speed = self._validate_speed(speed)
        duration = distance / speed if speed > 0 else 0

        rad = math.radians(self.angle)
        self.position["x"] -= distance * math.cos(rad)
        self.position["y"] -= distance * math.sin(rad)

        self.is_moving = True
        self.speed = speed
        self._drain_battery(distance)

        record = {
            "action": "move_backward",
            "distance": distance,
            "speed": speed,
            "duration": round(duration, 2),
            "timestamp": datetime.now().isoformat()
        }
        self.movement_history.append(record)
        logger.info(f"Moved backward {distance} units at speed {speed}")
        self.is_moving = False
        return record

    def rotate(self, degrees: float, direction: str = "clockwise") -> dict:
        """Rotate the robot by given degrees."""
        if direction == "clockwise":
            self.angle = (self.angle - degrees) % 360
        else:
            self.angle = (self.angle + degrees) % 360

        self._drain_battery(degrees * 0.1)

        record = {
            "action": "rotate",
            "degrees": degrees,
            "direction": direction,
            "new_angle": self.angle,
            "timestamp": datetime.now().isoformat()
        }
        self.movement_history.append(record)
        logger.info(f"Rotated {degrees}° {direction}. New angle: {self.angle}°")
        return record

    def stop(self) -> dict:
        """Stop all robot movement."""
        self.is_moving = False
        self.speed = 0.0
        record = {"action": "stop", "timestamp": datetime.now().isoformat()}
        self.movement_history.append(record)
        logger.info("Robot stopped")
        return record

    def set_led_color(self, r: int, g: int, b: int) -> None:
        """Set LED color using RGB values (0-255 each)."""
        self.led_color = {
            "r": max(0, min(255, r)),
            "g": max(0, min(255, g)),
            "b": max(0, min(255, b))
        }
        logger.info(f"LED color set to RGB({r}, {g}, {b})")

    def set_led_brightness(self, brightness: int) -> None:
        """Set LED brightness (0-100%)."""
        self.led_brightness = max(0, min(100, brightness))
        logger.info(f"LED brightness set to {self.led_brightness}%")

    def get_battery_level(self) -> float:
        """Return current battery level percentage."""
        return round(self.battery_level, 2)

    def get_status(self) -> dict:
        """Return complete robot status."""
        return {
            "name": self.name,
            "position": {k: round(v, 2) for k, v in self.position.items()},
            "angle": round(self.angle, 2),
            "speed": self.speed,
            "is_moving": self.is_moving,
            "battery_level": self.get_battery_level(),
            "led_color": self.led_color,
            "led_brightness": self.led_brightness,
            "movement_count": len(self.movement_history),
            "timestamp": datetime.now().isoformat()
        }

    def reset(self) -> None:
        """Reset robot to initial state."""
        self.position = {"x": 0.0, "y": 0.0}
        self.angle = 0.0
        self.speed = 0.0
        self.is_moving = False
        self.battery_level = 100.0
        self.led_color = {"r": 0, "g": 0, "b": 0}
        self.led_brightness = 100
        self.movement_history = []
        logger.info("Robot reset to initial state")

    def _validate_speed(self, speed: float) -> float:
        """Validate and return speed within allowed range."""
        if speed is None:
            return self.max_speed * 0.5
        return max(0.1, min(self.max_speed, speed))

    def _drain_battery(self, amount: float) -> None:
        """Simulate battery drain based on movement."""
        drain = amount * 0.01
        self.battery_level = max(0.0, self.battery_level - drain)
        if self.battery_level < 20:
            logger.warning(f"Low battery: {self.battery_level:.1f}%")
