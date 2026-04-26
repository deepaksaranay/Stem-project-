# 🤖 STEM Engineering Project

A comprehensive Python framework for robotics, sensors, data analysis, and advanced engineering applications.

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [API Reference](#api-reference)
- [Configuration](#configuration)
- [Usage Examples](#usage-examples)
- [Troubleshooting](#troubleshooting)
- [Future Roadmap](#future-roadmap)
- [Contributing](#contributing)
- [License](#license)

---

## ✨ Features

### 🤖 **Robot Control**
- Forward/backward movement with speed control
- 360° rotation (clockwise/counterclockwise)
- LED color control (RGB) and brightness adjustment
- Battery level tracking and monitoring
- Real-time position and angle reporting
- Movement history tracking

### 📊 **Sensor Management**
- **Temperature Sensor** - Environmental temperature monitoring
- **Humidity Sensor** - Moisture level detection
- **Distance Sensor** - Ultrasonic measurements
- **Accelerometer** - 3-axis motion detection
- **Gyroscope** - 3-axis rotation rate measurement
- Sensor calibration support
- Real-time data collection

### 📈 **Data Analysis**
- Statistical calculations (mean, median, standard deviation)
- Anomaly detection using z-score analysis
- Data logging with timestamps
- CSV export functionality
- Comprehensive data reporting

### 🎯 **Advanced Robotics**
- Path planning system with waypoint management
- 6-joint robotic arm control with gripper
- Computer vision with object detection
- Obstacle detection and avoidance
- Motion planning algorithms

### 🛠️ **Utilities**
- Comprehensive logging system
- JSON configuration management
- Distance and angle calculations
- Sensor data formatting
- Error handling and validation

---

## 🗂️ Project Structure

```
stem-engineering-project/
├── src/                          # Source code
│   ├── __init__.py              # Package initialization
│   ├── robotics.py              # Robot controller
│   ├── sensors.py               # Sensor implementations
│   ├── data_analysis.py         # Data analysis tools
│   ├── utils.py                 # Utility functions
│   └── advanced_robotics.py     # Advanced features
├── configs/                      # Configuration files
│   └── default_config.json      # Default settings
├── data/                         # Data storage
│   ├── raw/                     # Raw sensor data
│   └── processed/               # Processed data
├── logs/                         # Log files
├── tests/                        # Unit tests
├── docs/                         # Documentation
├── assets/                       # Images and diagrams
├── main.py                       # Entry point
├── create.py                     # Project setup script
├── requirements.txt              # Dependencies
├── README.md                     # This file
└── .gitignore                    # Git configuration
```

---

## 📥 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step-by-Step Installation

1. **Clone the repository:**
```bash
git clone https://github.com/deepaksaranay/stem-engineering-project.git
cd stem-engineering-project
```

2. **Create a virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Verify installation:**
```bash
python -c "import src; print('Installation successful!')"
```

---

## 🚀 Quick Start

### Basic Usage

```python
from src.robotics import RobotController
from src.sensors import TemperatureSensor, HumiditySensor
from src.utils import setup_logging

# Setup logging
logger = setup_logging()

# Initialize robot
robot = RobotController(name="MyRobot", max_speed=100.0)

# Move robot
robot.move_forward(distance=50, speed=75)
robot.rotate(degrees=90, direction="clockwise")

# Control LED
robot.set_led_color(255, 0, 0)  # Red color
robot.set_led_brightness(80)

# Get robot status
status = robot.get_status()
print(status)

# Initialize sensors
temp_sensor = TemperatureSensor()
humidity_sensor = HumiditySensor()

# Get sensor readings
temp_reading = temp_sensor.get_reading()
humidity_reading = humidity_sensor.get_reading()

print(temp_reading)
print(humidity_reading)
```

### Run Demo
```bash
python main.py
```

---

## 📚 API Reference

### RobotController

#### Initialization
```python
robot = RobotController(name="Robot_01", max_speed=100.0)
```

**Parameters:**
- `name` (str): Robot identifier
- `max_speed` (float): Maximum speed in units/second

#### Methods

##### `move_forward(distance, speed=None)`
Move robot forward
```python
status = robot.move_forward(distance=100, speed=50)
```

##### `move_backward(distance, speed=None)`
Move robot backward
```python
status = robot.move_backward(distance=50)
```

##### `rotate(degrees, direction="clockwise")`
Rotate robot
```python
status = robot.rotate(degrees=90, direction="clockwise")
```

##### `set_led_color(r, g, b)`
Set LED color in RGB format
```python
robot.set_led_color(255, 0, 0)  # Red
```

##### `set_led_brightness(brightness)`
Set LED brightness (0-100%)
```python
robot.set_led_brightness(75)
```

##### `stop()`
Stop robot movement
```python
robot.stop()
```

##### `get_status()`
Get complete robot status
```python
status = robot.get_status()
```

##### `get_battery_level()`
Get battery level percentage
```python
battery = robot.get_battery_level()
```

##### `reset()`
Reset robot to initial state
```python
robot.reset()
```

---

### Sensors

#### TemperatureSensor
```python
temp_sensor = TemperatureSensor(sensor_id="TEMP_01")
temp_sensor.calibrate()
reading = temp_sensor.get_reading()
```

#### HumiditySensor
```python
humidity_sensor = HumiditySensor(sensor_id="HUM_01")
humidity_sensor.calibrate()
reading = humidity_sensor.get_reading()
```

#### DistanceSensor
```python
distance_sensor = DistanceSensor(sensor_id="DIST_01")
distance_sensor.calibrate()
reading = distance_sensor.get_reading()
```

#### Accelerometer
```python
accel = Accelerometer(sensor_id="ACC_01")
accel.calibrate()
reading = accel.get_reading()
# Returns: {'x': float, 'y': float, 'z': float}
```

#### Gyroscope
```python
gyro = Gyroscope(sensor_id="GYR_01")
gyro.calibrate()
reading = gyro.get_reading()
# Returns: {'roll': float, 'pitch': float, 'yaw': float}
```

---

### DataAnalyzer

```python
from src.data_analysis import DataAnalyzer

analyzer = DataAnalyzer()

# Add data
analyzer.add_data([10, 15, 20, 25, 30])

# Calculate statistics
stats = analyzer.calculate_statistics()
# Returns: {count, mean, median, min, max, stdev}

# Detect anomalies
anomalies = analyzer.detect_anomalies(threshold=2.0)
```

---

### RoboticArm

```python
from src.advanced_robotics import RoboticArm

arm = RoboticArm(arm_id="ARM_01")

# Set joint angle
arm.set_joint_angle(joint=0, angle=45.0)

# Move gripper
arm.move_gripper(position=100)  # 0=open, 100=closed
```

---

### PathPlanner

```python
from src.advanced_robotics import PathPlanner

planner = PathPlanner()

# Add waypoints
planner.add_waypoint(x=100, y=100)
planner.add_waypoint(x=200, y=150)
planner.add_waypoint(x=150, y=300)

# Get planned path
path = planner.plan_path()
```

---

### VisionSystem

```python
from src.advanced_robotics import VisionSystem

vision = VisionSystem()

# Detect objects
objects = vision.detect_objects()
for obj in objects:
    print(f"Object: {obj['type']}, Position: ({obj['x']}, {obj['y']})")
```

---

## ⚙️ Configuration

### Default Configuration

The `configs/default_config.json` file contains:

```json
{
  "project": "STEM Engineering Project",
  "version": "1.0.0",
  "robot": {
    "name": "Robot_01",
    "max_speed": 100.0,
    "battery_warning_level": 20.0
  },
  "sensors": {
    "temperature": {
      "enabled": true,
      "interval": 5
    },
    "humidity": {
      "enabled": true,
      "interval": 5
    },
    "distance": {
      "enabled": true,
      "interval": 3
    }
  },
  "logging": {
    "level": "INFO",
    "file": "logs/stem_engineering.log"
  }
}
```

### Load and Save Configuration

```python
from src.utils import load_config, save_config

# Load configuration
config = load_config('configs/default_config.json')

# Modify configuration
config['robot']['max_speed'] = 150.0

# Save configuration
save_config(config, 'configs/custom_config.json')
```

---

## 💡 Usage Examples

### Example 1: Basic Robot Control

```python
from src.robotics import RobotController
from src.utils import setup_logging

logger = setup_logging()

# Create robot
robot = RobotController(name="Explorer_Bot", max_speed=80.0)

# Execute movement sequence
print("Starting movement sequence...")

robot.move_forward(distance=100, speed=60)
logger.info(f"Moved forward. Position: {robot.position}")

robot.rotate(degrees=45, direction="clockwise")
logger.info(f"Rotated. Angle: {robot.angle}°")

robot.move_forward(distance=50)
logger.info(f"Moved forward again. Position: {robot.position}")

robot.set_led_color(0, 255, 0)  # Green
robot.set_led_brightness(100)
logger.info(f"LED set to green at full brightness")

# Print status
print("\nFinal Robot Status:")
print(robot.get_status())

robot.stop()
```

### Example 2: Sensor Data Collection

```python
from src.sensors import TemperatureSensor, HumiditySensor, DistanceSensor
import time

# Initialize sensors
temp_sensor = TemperatureSensor()
humidity_sensor = HumiditySensor()
distance_sensor = DistanceSensor()

# Calibrate sensors
print("Calibrating sensors...")
temp_sensor.calibrate()
humidity_sensor.calibrate()
distance_sensor.calibrate()

# Collect data
print("Collecting sensor data...")
for i in range(5):
    temp = temp_sensor.get_reading()
    humidity = humidity_sensor.get_reading()
    distance = distance_sensor.get_reading()
    
    print(f"\n--- Reading {i+1} ---")
    print(f"Temperature: {temp['value']}{temp['unit']}")
    print(f"Humidity: {humidity['value']}{humidity['unit']}")
    print(f"Distance: {distance['value']}{distance['unit']}")
    
    time.sleep(1)
```

### Example 3: Data Analysis

```python
from src.data_analysis import DataAnalyzer
import random

# Create analyzer
analyzer = DataAnalyzer()

# Simulate sensor readings
sensor_data = [random.uniform(20, 30) for _ in range(100)]
analyzer.add_data(sensor_data)

# Calculate statistics
stats = analyzer.calculate_statistics()
print("Statistics:")
print(f"Mean: {stats['mean']}")
print(f"Median: {stats['median']}")
print(f"Std Dev: {stats['stdev']}")
print(f"Min: {stats['min']}")
print(f"Max: {stats['max']}")

# Detect anomalies
anomalies = analyzer.detect_anomalies(threshold=2.5)
print(f"\nAnomalies detected: {len(anomalies)}")
for anomaly in anomalies:
    print(f"  Value: {anomaly['value']}, Z-score: {anomaly['z_score']}")
```

### Example 4: Robotic Arm Control

```python
from src.advanced_robotics import RoboticArm, PathPlanner

# Create robotic arm
arm = RoboticArm(arm_id="ARM_01")

# Set arm position
print("Setting arm position...")
for joint in range(6):
    arm.set_joint_angle(joint=joint, angle=45.0)

# Open gripper
print("Opening gripper...")
arm.move_gripper(position=0)

# Pick up object
print("Closing gripper...")
arm.move_gripper(position=100)

# Path planning
print("\nPath Planning:")
planner = PathPlanner()
planner.add_waypoint(0, 0)
planner.add_waypoint(100, 100)
planner.add_waypoint(200, 50)

path = planner.plan_path()
print(f"Planned path with {len(path)} waypoints")
```

### Example 5: Complete Integration

```python
from src.robotics import RobotController
from src.sensors import TemperatureSensor, Accelerometer
from src.data_analysis import DataAnalyzer
from src.utils import setup_logging

logger = setup_logging()

# Initialize components
robot = RobotController(name="IntegratedBot")
temp_sensor = TemperatureSensor()
accel = Accelerometer()
analyzer = DataAnalyzer()

# Perform integrated operation
print("Starting integrated operation...")

# Move and collect data simultaneously
robot.move_forward(distance=100)
logger.info("Robot moving forward")

temp_readings = []
for _ in range(10):
    temp = temp_sensor.get_reading()
    accel_data = accel.get_reading()
    temp_readings.append(temp['value'])
    
    logger.info(f"Temp: {temp['value']}°C, Accel: {accel_data}")

# Analyze collected data
analyzer.add_data(temp_readings)
stats = analyzer.calculate_statistics()

print(f"\nAnalysis Results:")
print(f"Average Temperature: {stats['mean']}°C")
print(f"Temperature Range: {stats['min']}°C - {stats['max']}°C")

robot.stop()
logger.info("Operation completed")
```

---

## 🔧 Troubleshooting

### Issue: Import Errors
**Solution:** Ensure you're in the correct directory and virtual environment is activated.
```bash
source venv/bin/activate
python -c "import src"
```

### Issue: Sensor Readings Return None
**Solution:** Calibrate sensors before reading.
```python
sensor.calibrate()
reading = sensor.get_reading()
```

### Issue: Configuration File Not Found
**Solution:** Ensure `configs/` directory exists and default_config.json is present.
```bash
mkdir -p configs
python create.py
```

### Issue: Permission Denied on Logs
**Solution:** Ensure logs directory has write permissions.
```bash
chmod -R 755 logs/
```

### Issue: Module Not Found
**Solution:** Install all dependencies.
```bash
pip install -r requirements.txt
```

---

## 🛣️ Future Roadmap

- [ ] Real-time sensor data visualization dashboard
- [ ] Wireless communication protocol (Bluetooth/WiFi)
- [ ] Machine learning integration for predictive maintenance
- [ ] 3D trajectory visualization
- [ ] Database integration for long-term data storage
- [ ] Web API for remote robot control
- [ ] ROS (Robot Operating System) integration
- [ ] Support for multiple robots simultaneously
- [ ] AI-based object recognition
- [ ] Automated calibration routines

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 📞 Support

For questions or issues, please:
- Open an issue on GitHub
- Contact the development team
- Check the documentation in `/docs`

---

## 🎓 Educational Value

This project is designed to teach:
- **Robotics Fundamentals** - Motion control, kinematics
- **Sensor Integration** - Data collection and calibration
- **Data Analysis** - Statistics and anomaly detection
- **Software Engineering** - Code organization, documentation
- **System Integration** - Multiple component coordination

---

## 🏆 Acknowledgments

- Python robotics community
- Open-source sensor libraries
- Contributors and testers

---

**Last Updated:** 2026-04-26  
**Version:** 1.0.0  
**Author:** STEM Engineering Team

---

## Quick Links

- [GitHub Repository](https://github.com/deepaksaranay/stem-engineering-project)
- [Documentation](./docs)
- [API Reference](#api-reference)
- [Examples](./examples)

---

*Happy Engineering! 🚀*