"""
advanced_robotics.py - Advanced Robotics Features
STEM Engineering Project
"""

import math
import random
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class RoboticArm:
    """
    6-joint robotic arm controller with gripper support.
    Joint angles in degrees; gripper position 0 (open) to 100 (closed).
    """

    NUM_JOINTS = 6

    def __init__(self, arm_id: str = "ARM_01"):
        self.arm_id = arm_id
        self.joint_angles = [0.0] * self.NUM_JOINTS
        self.gripper_position = 0  # 0 = open, 100 = closed
        self.is_enabled = True
        self.history = []
        logger.info(f"RoboticArm '{self.arm_id}' initialized with {self.NUM_JOINTS} joints")

    def set_joint_angle(self, joint: int, angle: float) -> dict:
        """Set a specific joint to a given angle (-180 to 180 degrees)."""
        if not (0 <= joint < self.NUM_JOINTS):
            raise ValueError(f"Joint index must be 0-{self.NUM_JOINTS - 1}, got {joint}")

        angle = max(-180.0, min(180.0, angle))
        self.joint_angles[joint] = round(angle, 2)

        record = {
            "action": "set_joint",
            "joint": joint,
            "angle": angle,
            "timestamp": datetime.now().isoformat()
        }
        self.history.append(record)
        logger.info(f"Joint {joint} set to {angle}°")
        return record

    def move_gripper(self, position: int) -> dict:
        """Move gripper: 0 = fully open, 100 = fully closed."""
        self.gripper_position = max(0, min(100, position))
        state = "closed" if position >= 100 else "open" if position <= 0 else "partial"

        record = {
            "action": "move_gripper",
            "position": self.gripper_position,
            "state": state,
            "timestamp": datetime.now().isoformat()
        }
        self.history.append(record)
        logger.info(f"Gripper moved to position {self.gripper_position} ({state})")
        return record

    def reset(self) -> None:
        """Reset all joints and gripper to home position."""
        self.joint_angles = [0.0] * self.NUM_JOINTS
        self.gripper_position = 0
        logger.info(f"RoboticArm '{self.arm_id}' reset to home position")

    def get_status(self) -> dict:
        """Return current arm status."""
        return {
            "arm_id": self.arm_id,
            "joint_angles": self.joint_angles,
            "gripper_position": self.gripper_position,
            "is_enabled": self.is_enabled,
            "move_count": len(self.history)
        }


class PathPlanner:
    """
    Waypoint-based 2D path planner with distance calculation.
    """

    def __init__(self):
        self.waypoints = []
        self.planned_path = []
        logger.info("PathPlanner initialized")

    def add_waypoint(self, x: float, y: float, label: str = "") -> dict:
        """Add a waypoint to the plan."""
        wp = {
            "id": len(self.waypoints),
            "x": round(x, 2),
            "y": round(y, 2),
            "label": label or f"WP_{len(self.waypoints)}",
            "added_at": datetime.now().isoformat()
        }
        self.waypoints.append(wp)
        logger.info(f"Waypoint added: ({x}, {y}) — {wp['label']}")
        return wp

    def plan_path(self) -> list:
        """Generate a path through all waypoints with distances."""
        if len(self.waypoints) < 2:
            logger.warning("Need at least 2 waypoints to plan a path")
            return self.waypoints

        path = []
        total_distance = 0.0

        for i, wp in enumerate(self.waypoints):
            entry = dict(wp)
            if i > 0:
                prev = self.waypoints[i - 1]
                dist = math.sqrt((wp["x"] - prev["x"]) ** 2 + (wp["y"] - prev["y"]) ** 2)
                entry["distance_from_prev"] = round(dist, 2)
                total_distance += dist
            else:
                entry["distance_from_prev"] = 0.0
            path.append(entry)

        self.planned_path = path
        logger.info(f"Path planned: {len(path)} waypoints, total distance={round(total_distance, 2)}")
        return path

    def clear(self) -> None:
        """Clear all waypoints and planned path."""
        self.waypoints = []
        self.planned_path = []
        logger.info("PathPlanner cleared")

    def get_total_distance(self) -> float:
        """Return total path distance."""
        if not self.planned_path:
            self.plan_path()
        return sum(wp.get("distance_from_prev", 0) for wp in self.planned_path)


class VisionSystem:
    """
    Simulated computer vision system for object detection and obstacle avoidance.
    """

    OBJECT_TYPES = ["box", "sphere", "cylinder", "cone", "person", "obstacle"]

    def __init__(self, vision_id: str = "CAM_01", fov: float = 90.0):
        self.vision_id = vision_id
        self.fov = fov  # Field of view in degrees
        self.detected_objects = []
        self.frame_count = 0
        logger.info(f"VisionSystem '{self.vision_id}' initialized with FOV={fov}°")

    def detect_objects(self, num_objects: int = None) -> list:
        """Simulate object detection and return a list of detected objects."""
        self.frame_count += 1
        count = num_objects if num_objects is not None else random.randint(0, 5)
        objects = []

        for i in range(count):
            obj = {
                "id": f"OBJ_{self.frame_count}_{i}",
                "type": random.choice(self.OBJECT_TYPES),
                "x": round(random.uniform(-100, 100), 2),
                "y": round(random.uniform(10, 300), 2),
                "confidence": round(random.uniform(0.6, 1.0), 3),
                "distance_cm": round(random.uniform(20, 400), 2),
                "frame": self.frame_count,
                "timestamp": datetime.now().isoformat()
            }
            objects.append(obj)

        self.detected_objects = objects
        logger.info(f"Frame {self.frame_count}: detected {len(objects)} objects")
        return objects

    def detect_obstacles(self, safety_distance: float = 50.0) -> list:
        """Return objects that are within the safety distance."""
        all_objects = self.detect_objects()
        obstacles = [o for o in all_objects if o["distance_cm"] <= safety_distance]
        logger.info(f"Obstacles within {safety_distance}cm: {len(obstacles)}")
        return obstacles

    def get_frame_info(self) -> dict:
        """Return information about the last processed frame."""
        return {
            "vision_id": self.vision_id,
            "fov": self.fov,
            "frames_processed": self.frame_count,
            "last_detection_count": len(self.detected_objects)
        }
