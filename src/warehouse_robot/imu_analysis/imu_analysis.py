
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

imu_msgs = []
imu_timestamps = []
imu_angular_velocity_x = []
imu_angular_velocity_y = []
imu_angular_velocity_z = []

imu_linear_acceleration_x = []
imu_linear_acceleration_y = []
imu_linear_acceleration_z = []


while reader.has_next():
    topic, data, bag_timestamp = reader.read_next()

    if topic == "/imu":
        imu_msg = deserialize_message(data, imu_type)
        imu_msgs.append(imu_msg)
        imu_timestamp=(
            imu_msg.header.stamp.sec * 1_000_000_000
          + imu_msg.header.stamp.nanosec
        )
        imu_angular_velocity_x.append(imu_msg.angular_velocity.x)
        imu_angular_velocity_y.append(imu_msg.angular_velocity.y)
        imu_angular_velocity_z.append(imu_msg.angular_velocity.z)
        imu_linear_acceleration_x.append(imu_msg.linear_acceleration.x)
        imu_linear_acceleration_y.append(imu_msg.linear_acceleration.y)
        imu_linear_acceleration_z.append(imu_msg.linear_acceleration.z)

        imu_timestamps.append(imu_timestamp)

imu_timestamps = np.array(imu_timestamps, dtype=np.int64)

imu_angular_velocity_x= np.array(imu_angular_velocity_x, dtype=np.float64)
imu_angular_velocity_y= np.array(imu_angular_velocity_y, dtype=np.float64)
imu_angular_velocity_z= np.array(imu_angular_velocity_z, dtype=np.float64)

imu_linear_acceleration_x= np.array(imu_linear_acceleration_x, dtype=np.float64)
imu_linear_acceleration_y= np.array(imu_linear_acceleration_y, dtype=np.float64)
imu_linear_acceleration_z= np.array(imu_linear_acceleration_z, dtype=np.float64)


imu_intervals = np.diff(imu_timestamps) / 1e9

print("\nIMU Header Timestamp Analysis")
print(f"Average: {np.mean(imu_intervals) * 1000:.3f} ms")
print(f"Minimum: {np.min(imu_intervals) * 1000:.3f} ms")
print(f"Maximum: {np.max(imu_intervals) * 1000:.3f} ms")

print("\nIMU Angular Velocity Analysis X")
print(f"Average X: {np.mean(imu_angular_velocity_x):.3f} rad/sec")
print(f"Min X: {np.min(imu_angular_velocity_x):.3f} rad/sec")
print(f"Max X: {np.max(imu_angular_velocity_x):.3f} rad/sec")
print(f"Std X: {np.std(imu_angular_velocity_x):.3f} rad/sec")


print("\nIMU Angular Velocity Analysis Y")
print(f"Average Y: {np.mean(imu_angular_velocity_y):.3f} rad/sec")
print(f"Min Y: {np.min(imu_angular_velocity_y):.3f} rad/sec")
print(f"Max Y: {np.max(imu_angular_velocity_y):.3f} rad/sec")
print(f"Std Y: {np.std(imu_angular_velocity_y):.3f} rad/sec")

print("\nIMU Angular Velocity Analysis Z")
print(f"Average Z: {np.mean(imu_angular_velocity_z):.3f} rad/sec")
print(f"Min Z: {np.min(imu_angular_velocity_z):.3f} rad/sec")
print(f"Max Z: {np.max(imu_angular_velocity_z):.3f} rad/sec")
print(f"Std Z: {np.std(imu_angular_velocity_z):.3f} rad/sec")

print("\nIMU Linear Acceleration Analysis X")
print(f"Average X: {np.mean(imu_linear_acceleration_x):.3f} m/s²")
print(f"Min X: {np.min(imu_linear_acceleration_x):.3f} m/s²")
print(f"Max X: {np.max(imu_linear_acceleration_x):.3f} m/s²")
print(f"Std X: {np.std(imu_linear_acceleration_x):.3f} m/s²")

print("\nIMU Linear Acceleration Analysis Y")
print(f"Average Y: {np.mean(imu_linear_acceleration_y):.3f} m/s²")
print(f"Min Y: {np.min(imu_linear_acceleration_y):.3f} m/s²")
print(f"Max Y: {np.max(imu_linear_acceleration_y):.3f} m/s²")
print(f"Std Y: {np.std(imu_linear_acceleration_y):.3f} m/s²")

print("\nIMU Linear Acceleration Analysis Z")
print(f"Average Z: {np.mean(imu_linear_acceleration_z):.3f} m/s²")
print(f"Min Z: {np.min(imu_linear_acceleration_z):.3f} m/s²")
print(f"Max Z: {np.max(imu_linear_acceleration_z):.3f} m/s²")
print(f"Std Z: {np.std(imu_linear_acceleration_z):.3f} m/s²")

group_size = len(imu_msgs) // 4

for i in range(0, len(imu_msgs), group_size):
    group = imu_msgs[i:i + group_size]

    angular_velocity_x = [
        msg.angular_velocity.x for msg in group
    ]
 
    print(f"\nGroup {i // group_size + 1}")
    print(f"Samples: {len(group)}")
    print(f"Mean: {np.mean(angular_velocity_x):.6f}")
    print(f"Standard deviation: {np.std(angular_velocity_x):.6f}")

print(f"\nTotal IMU messages: {len(imu_msgs)}")
