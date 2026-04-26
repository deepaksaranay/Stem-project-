"""
main.py - STEM Engineering Project Entry Point
Run this file to see a full demonstration of all modules.
"""

import time
import random
from src.utils import setup_logging, load_config, ensure_dirs
from src.robotics import RobotController
from src.sensors import (
    TemperatureSensor, HumiditySensor,
    DistanceSensor, Accelerometer, Gyroscope, SensorHub
)
from src.data_analysis import DataAnalyzer
from src.advanced_robotics import RoboticArm, PathPlanner, VisionSystem


def demo_robot_control(logger):
    print("\n" + "="*50)
    print("🤖  DEMO 1: Robot Control")
    print("="*50)

    robot = RobotController(name="Explorer_Bot", max_speed=80.0)

    robot.move_forward(distance=100, speed=60)
    logger.info(f"Position after forward: {robot.position}")

    robot.rotate(degrees=90, direction="clockwise")
    logger.info(f"Angle after rotation: {robot.angle}°")

    robot.move_forward(distance=50)
    robot.set_led_color(0, 255, 0)   # Green
    robot.set_led_brightness(100)

    status = robot.get_status()
    print(f"\n  Robot Status:")
    for k, v in status.items():
        print(f"    {k}: {v}")

    robot.stop()


def demo_sensors(logger):
    print("\n" + "="*50)
    print("📊  DEMO 2: Sensor Data Collection")
    print("="*50)

    hub = SensorHub()
    hub.add_sensor(TemperatureSensor("TEMP_01"))
    hub.add_sensor(HumiditySensor("HUM_01"))
    hub.add_sensor(DistanceSensor("DIST_01"))
    hub.add_sensor(Accelerometer("ACC_01"))
    hub.add_sensor(Gyroscope("GYR_01"))

    hub.calibrate_all()
    print("\n  Collecting 3 readings from all sensors...")
    for i in range(3):
        print(f"\n  --- Reading {i+1} ---")
        readings = hub.read_all()
        for sid, reading in readings.items():
            val = reading.get("value")
            unit = reading.get("unit", "")
            print(f"    {sid}: {val} {unit}")
        time.sleep(0.2)


def demo_data_analysis(logger):
    print("\n" + "="*50)
    print("📈  DEMO 3: Data Analysis")
    print("="*50)

    analyzer = DataAnalyzer(name="TempAnalyzer")
    data = [random.uniform(18, 30) for _ in range(50)]
    data += [45.0, 2.0]  # inject anomalies
    analyzer.add_data(data)

    stats = analyzer.calculate_statistics()
    print("\n  Statistics:")
    for k, v in stats.items():
        print(f"    {k}: {v}")

    anomalies = analyzer.detect_anomalies(threshold=2.5)
    print(f"\n  Anomalies detected: {len(anomalies)}")
    for a in anomalies:
        print(f"    Value: {a['value']}, Z-score: {a['z_score']}")

    ensure_dirs("data/processed")
    analyzer.export_csv("data/processed/temp_export.csv")
    print("  Data exported to data/processed/temp_export.csv")


def demo_advanced_robotics(logger):
    print("\n" + "="*50)
    print("🎯  DEMO 4: Advanced Robotics")
    print("="*50)

    # Robotic Arm
    arm = RoboticArm(arm_id="ARM_01")
    print("\n  Setting joint angles...")
    for j in range(6):
        arm.set_joint_angle(joint=j, angle=30.0 * (j + 1))
    arm.move_gripper(position=100)
    print(f"  Arm Status: {arm.get_status()}")

    # Path Planner
    planner = PathPlanner()
    waypoints = [(0, 0), (100, 50), (200, 0), (150, 150)]
    print("\n  Planning path through waypoints...")
    for x, y in waypoints:
        planner.add_waypoint(x, y)
    path = planner.plan_path()
    print(f"  Total path distance: {planner.get_total_distance()} units")

    # Vision System
    vision = VisionSystem(vision_id="CAM_01", fov=90.0)
    print("\n  Running object detection...")
    objects = vision.detect_objects()
    for obj in objects:
        print(f"    [{obj['type']}] at ({obj['x']}, {obj['y']}) — {obj['confidence']*100:.1f}% confidence")

    obstacles = vision.detect_obstacles(safety_distance=80)
    print(f"\n  Obstacles within 80cm: {len(obstacles)}")


def main():
    ensure_dirs("logs", "data/raw", "data/processed", "configs")
    logger = setup_logging()

    print("\n" + "🚀 " * 15)
    print("   STEM Engineering Project — Full Demo")
    print("🚀 " * 15)

    demo_robot_control(logger)
    demo_sensors(logger)
    demo_data_analysis(logger)
    demo_advanced_robotics(logger)

    print("\n" + "✅ " * 15)
    print("   All demos completed successfully!")
    print("✅ " * 15 + "\n")


if __name__ == "__main__":
    main()
