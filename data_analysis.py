"""
data_analysis.py - Data Analysis Tools
STEM Engineering Project
"""

import csv
import json
import math
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class DataAnalyzer:
    """
    Analyzes sensor data with statistics, anomaly detection,
    CSV export, and report generation.
    """

    def __init__(self, name: str = "Analyzer"):
        self.name = name
        self.data = []
        self.log = []
        self.created_at = datetime.now().isoformat()
        logger.info(f"DataAnalyzer '{self.name}' initialized")

    def add_data(self, values: list) -> int:
        """Add a list of numeric values to the dataset."""
        valid = [v for v in values if isinstance(v, (int, float))]
        self.data.extend(valid)
        entry = {
            "added": len(valid),
            "skipped": len(values) - len(valid),
            "total": len(self.data),
            "timestamp": datetime.now().isoformat()
        }
        self.log.append(entry)
        logger.info(f"Added {len(valid)} values. Total: {len(self.data)}")
        return len(valid)

    def add_single(self, value: float, label: str = "") -> None:
        """Add a single data point."""
        if isinstance(value, (int, float)):
            self.data.append(value)
            logger.debug(f"Added single value: {value} ({label})")

    def calculate_statistics(self) -> dict:
        """Calculate descriptive statistics on the dataset."""
        if not self.data:
            logger.warning("No data available for statistics")
            return {}

        n = len(self.data)
        mean = sum(self.data) / n
        sorted_data = sorted(self.data)

        # Median
        mid = n // 2
        median = sorted_data[mid] if n % 2 != 0 else (sorted_data[mid - 1] + sorted_data[mid]) / 2

        # Standard deviation
        variance = sum((x - mean) ** 2 for x in self.data) / n
        stdev = math.sqrt(variance)

        stats = {
            "count": n,
            "mean": round(mean, 4),
            "median": round(median, 4),
            "min": round(min(self.data), 4),
            "max": round(max(self.data), 4),
            "stdev": round(stdev, 4),
            "variance": round(variance, 4),
            "range": round(max(self.data) - min(self.data), 4)
        }
        logger.info(f"Statistics calculated: mean={stats['mean']}, stdev={stats['stdev']}")
        return stats

    def detect_anomalies(self, threshold: float = 2.0) -> list:
        """Detect anomalies using z-score analysis."""
        if len(self.data) < 3:
            logger.warning("Not enough data to detect anomalies (need at least 3 points)")
            return []

        stats = self.calculate_statistics()
        mean = stats["mean"]
        stdev = stats["stdev"]

        if stdev == 0:
            return []

        anomalies = []
        for i, val in enumerate(self.data):
            z_score = abs((val - mean) / stdev)
            if z_score > threshold:
                anomalies.append({
                    "index": i,
                    "value": round(val, 4),
                    "z_score": round(z_score, 4),
                    "threshold": threshold
                })

        logger.info(f"Anomaly detection complete: {len(anomalies)} anomalies found")
        return anomalies

    def export_csv(self, filepath: str = "data/processed/export.csv") -> bool:
        """Export data to a CSV file."""
        try:
            with open(filepath, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["index", "value", "timestamp"])
                ts = datetime.now().isoformat()
                for i, val in enumerate(self.data):
                    writer.writerow([i, val, ts])
            logger.info(f"Data exported to '{filepath}'")
            return True
        except Exception as e:
            logger.error(f"CSV export failed: {e}")
            return False

    def generate_report(self) -> dict:
        """Generate a comprehensive data report."""
        stats = self.calculate_statistics()
        anomalies = self.detect_anomalies()
        report = {
            "analyzer": self.name,
            "generated_at": datetime.now().isoformat(),
            "statistics": stats,
            "anomalies": {
                "count": len(anomalies),
                "items": anomalies
            },
            "data_points": len(self.data),
            "log_entries": len(self.log)
        }
        logger.info("Report generated")
        return report

    def clear(self) -> None:
        """Clear all stored data."""
        self.data = []
        self.log = []
        logger.info("DataAnalyzer cleared")

    def get_data(self) -> list:
        """Return a copy of the current dataset."""
        return list(self.data)
