
import rosbag2_py
from rclpy.serialization import deserialize_message
from rosidl_runtime_py.utilities import get_message

import numpy as np


bag_path = "src/warehouse_robot/imu_analysis/data/rosbag2_2026_12_29-11_36_36"

reader = rosbag2_py.SequentialReader()

storage_options = rosbag2_py.StorageOptions(
    uri=bag_path,
    storage_id="mcap"
)

converter_options = rosbag2_py.ConverterOptions(
    input_serialization_format="cdr",
    output_serialization_format="cdr"
)

reader.open(storage_options, converter_options)

imu_type = get_message("sensor_msgs/msg/Imu")

imu_timestamps = []
imu_angular_velocity_x = []
imu_angular_velocity_y = []

while reader.has_next():
    topic, data, bag_timestamp = reader.read_next()

    if topic == "/imu":
        imu_msg = deserialize_message(data, imu_type)
        imu_timestamp=(
            imu_msg.header.stamp.sec * 1_000_000_000
          + imu_msg.header.stamp.nanosec
        )
        imu_angular_velocity_x.append(imu_msg.angular_velocity.x)
        imu_angular_velocity_y.append(imu_msg.angular_velocity.y)

        imu_timestamps.append(imu_timestamp)

imu_timestamps = np.array(imu_timestamps, dtype=np.int64)
imu_angular_velocity_x= np.array(imu_angular_velocity_x, dtype=np.float64)

imu_intervals = np.diff(imu_timestamps) / 1e9

print("\nIMU Header Timestamp Analysis")
print(f"Average: {np.mean(imu_intervals) * 1000:.3f} ms")
print(f"Minimum: {np.min(imu_intervals) * 1000:.3f} ms")
print(f"Maximum: {np.max(imu_intervals) * 1000:.3f} ms")
print("\nIMU Angular Velocity Analysis")
print(f"Average X: {np.mean(imu_angular_velocity_x):.3f} rad/sec")
print(f"Average Y: {np.mean(imu_angular_velocity_y):.3f} rad/sec")

print(f"Total IMU messages: {len(imu_timestamps)}")
