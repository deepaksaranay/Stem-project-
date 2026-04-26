"""
utils.py - Utility Functions
STEM Engineering Project
"""

import json
import math
import logging
import os
from datetime import datetime


def setup_logging(
    level: str = "INFO",
    log_file: str = "logs/stem_engineering.log"
) -> logging.Logger:
    """Configure and return the root logger."""
    os.makedirs(os.path.dirname(log_file), exist_ok=True)

    log_level = getattr(logging, level.upper(), logging.INFO)
    fmt = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"

    logging.basicConfig(
        level=log_level,
        format=fmt,
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_file)
        ]
    )
    logger = logging.getLogger("stem")
    logger.info(f"Logging initialized at level '{level}'")
    return logger


def load_config(filepath: str = "configs/default_config.json") -> dict:
    """Load JSON configuration from file."""
    try:
        with open(filepath, "r") as f:
            config = json.load(f)
        logging.getLogger("stem").info(f"Config loaded from '{filepath}'")
        return config
    except FileNotFoundError:
        logging.getLogger("stem").warning(f"Config file '{filepath}' not found. Using defaults.")
        return _default_config()
    except json.JSONDecodeError as e:
        logging.getLogger("stem").error(f"Invalid JSON in '{filepath}': {e}")
        return _default_config()


def save_config(config: dict, filepath: str = "configs/custom_config.json") -> bool:
    """Save configuration dictionary to JSON file."""
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, "w") as f:
            json.dump(config, f, indent=2)
        logging.getLogger("stem").info(f"Config saved to '{filepath}'")
        return True
    except Exception as e:
        logging.getLogger("stem").error(f"Failed to save config: {e}")
        return False


def calculate_distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Calculate Euclidean distance between two 2D points."""
    return round(math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2), 4)


def calculate_angle(x1: float, y1: float, x2: float, y2: float) -> float:
    """Calculate angle (degrees) from point 1 to point 2."""
    angle_rad = math.atan2(y2 - y1, x2 - x1)
    return round(math.degrees(angle_rad) % 360, 4)


def format_sensor_data(sensor_id: str, value, unit: str) -> str:
    """Format a sensor reading into a human-readable string."""
    if isinstance(value, dict):
        parts = ", ".join(f"{k}={v}" for k, v in value.items())
        return f"[{sensor_id}] {parts} {unit}"
    return f"[{sensor_id}] {value} {unit}"


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp a value between min and max bounds."""
    return max(min_val, min(max_val, value))


def timestamp() -> str:
    """Return current ISO 8601 timestamp."""
    return datetime.now().isoformat()


def ensure_dirs(*paths: str) -> None:
    """Create directories if they don't exist."""
    for path in paths:
        os.makedirs(path, exist_ok=True)


def _default_config() -> dict:
    """Return default configuration dictionary."""
    return {
        "project": "STEM Engineering Project",
        "version": "1.0.0",
        "robot": {
            "name": "Robot_01",
            "max_speed": 100.0,
            "battery_warning_level": 20.0
        },
        "sensors": {
            "temperature": {"enabled": True, "interval": 5},
            "humidity": {"enabled": True, "interval": 5},
            "distance": {"enabled": True, "interval": 3}
        },
        "logging": {
            "level": "INFO",
            "file": "logs/stem_engineering.log"
        }
    }
