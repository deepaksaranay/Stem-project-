"""
sensors.py - Sensor Implementations
STEM Engineering Project
"""

import random
import logging
from datetime import datetime
from abc import ABC, abstractmethod

logger = logging.getLogger(__name__)


class BaseSensor(ABC):
    """Abstract base class for all sensors."""

    def __init__(self, sensor_id: str = None, sensor_type: str = "generic"):
        self.sensor_id = sensor_id or f"{sensor_type.upper()}_{random.randint(100, 999)}"
        self.sensor_type = sensor_type
        self.is_calibrated = False
        self.readings = []
        self.created_at = datetime.now().isoformat()
        logger.info(f"Sensor '{self.sensor_id}' of type '{sensor_type}' initialized")

    def calibrate(self) -> bool:
        """Calibrate the sensor."""
        self.is_calibrated = True
        logger.info(f"Sensor '{self.sensor_id}' calibrated successfully")
        return True

    @abstractmethod
    def get_reading(self) -> dict:
        """Get a sensor reading."""
        pass

    def get_history(self) -> list:
        """Return all past readings."""
        return self.readings

    def clear_history(self) -> None:
        """Clear reading history."""
        self.readings = []
        logger.info(f"Sensor '{self.sensor_id}' history cleared")

    def _record(self, value, unit: str) -> dict:
        """Record and return a reading."""
        reading = {
            "sensor_id": self.sensor_id,
            "type": self.sensor_type,
            "value": value,
            "unit": unit,
            "calibrated": self.is_calibrated,
            "timestamp": datetime.now().isoformat()
        }
        self.readings.append(reading)
        return reading


class TemperatureSensor(BaseSensor):
    """Environmental temperature sensor (°C)."""

    def __init__(self, sensor_id: str = None):
        super().__init__(sensor_id, "temperature")
        self._base_temp = 22.0

    def get_reading(self) -> dict:
        noise = random.uniform(-0.5, 0.5)
        value = round(self._base_temp + noise, 2)
        logger.debug(f"Temperature reading: {value}°C")
        return self._record(value, "°C")


class HumiditySensor(BaseSensor):
    """Humidity sensor (%)."""

    def __init__(self, sensor_id: str = None):
        super().__init__(sensor_id, "humidity")
        self._base_humidity = 55.0

    def get_reading(self) -> dict:
        noise = random.uniform(-2.0, 2.0)
        value = round(max(0, min(100, self._base_humidity + noise)), 2)
        logger.debug(f"Humidity reading: {value}%")
        return self._record(value, "%")


class DistanceSensor(BaseSensor):
    """Ultrasonic distance sensor (cm)."""

    def __init__(self, sensor_id: str = None, max_range: float = 400.0):
        super().__init__(sensor_id, "distance")
        self.max_range = max_range

    def get_reading(self) -> dict:
        value = round(random.uniform(5.0, self.max_range), 2)
        logger.debug(f"Distance reading: {value} cm")
        return self._record(value, "cm")


class Accelerometer(BaseSensor):
    """3-axis accelerometer (m/s²)."""

    def __init__(self, sensor_id: str = None):
        super().__init__(sensor_id, "accelerometer")

    def get_reading(self) -> dict:
        value = {
            "x": round(random.uniform(-9.8, 9.8), 4),
            "y": round(random.uniform(-9.8, 9.8), 4),
            "z": round(random.uniform(-9.8, 9.8), 4)
        }
        logger.debug(f"Accelerometer reading: {value}")
        return self._record(value, "m/s²")


class Gyroscope(BaseSensor):
    """3-axis gyroscope (°/s)."""

    def __init__(self, sensor_id: str = None):
        super().__init__(sensor_id, "gyroscope")

    def get_reading(self) -> dict:
        value = {
            "roll":  round(random.uniform(-180, 180), 4),
            "pitch": round(random.uniform(-90, 90), 4),
            "yaw":   round(random.uniform(-180, 180), 4)
        }
        logger.debug(f"Gyroscope reading: {value}")
        return self._record(value, "°/s")


class SensorHub:
    """Manages multiple sensors and aggregates readings."""

    def __init__(self):
        self.sensors = {}
        logger.info("SensorHub initialized")

    def add_sensor(self, sensor: BaseSensor) -> None:
        self.sensors[sensor.sensor_id] = sensor
        logger.info(f"Sensor '{sensor.sensor_id}' added to hub")

    def calibrate_all(self) -> dict:
        results = {}
        for sid, sensor in self.sensors.items():
            results[sid] = sensor.calibrate()
        return results

    def read_all(self) -> dict:
        readings = {}
        for sid, sensor in self.sensors.items():
            try:
                readings[sid] = sensor.get_reading()
            except Exception as e:
                logger.error(f"Error reading sensor '{sid}': {e}")
                readings[sid] = {"error": str(e)}
        return readings

    def get_sensor(self, sensor_id: str) -> BaseSensor:
        return self.sensors.get(sensor_id)
