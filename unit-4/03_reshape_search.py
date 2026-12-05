# import numpy as np
#
# stream = np.array([31.2, 60, 120, 31.4, 59, 118, 31.9, 61, 987, 32.0, 58, 121, 32.3, 60, 119])
#
# samples = stream.reshape(-1, 3)
# print(samples.shape)
# print(samples)
# print("mean per sensor: ", samples.mean(axis = 0).round(1))
# print("max per sample:", samples.max(axis=1))

# import numpy as np
#
# m = np.array([[1, 2, 3],
#              [4, 5, 6]])
# print("sum all: ", m.sum())
# print("axis=0: ", m.sum(axis=0))
# print("axis=1 :", m.sum(axis=1))

# import numpy as np
#
# x = np.array([0.0, 1.2, 2.5])
# y = np.array([0.0, 0.8, 1.4])
# print(np.vstack([x, y]))
# print(np.column_stack([x, y]))
# print(np.concatenate([x, y]))

# import numpy as np
#
# battery = np.array([67, 15, 88, 42, 9])
# names = np.array(["R1", "R2", "R3", "D1", "D2"])
#
# print(np.sort(battery))
# order = np.argsort(battery)
# print(order)
# print(names[order])
# print("lowest:", names[order[0]], "highest:", names[order[-1]])

# import numpy as np
# sonar = np.array([120, 118, 125, 987, 122, 119, 1012, 121])
# spikes = np.where(sonar > 500)[0]
# print("spike indices:", spikes)
# print("max at index:", np.argmax(sonar))
# cleaned = np.where(sonar > 500, 500, sonar)
# print(cleaned)

"""
    RESHAPE np.arange(1, 13) INTO 4 SAMPLES BY 3 SENSORS. PRINT IT, THE MEAN OF EACH SENSOR,
    AND THE INDEX OF THE SAMPLE WITH THE LARGEST VALUE OF SENSOR 2 (THE MIDDLE COLUMN).
"""
import numpy as np

# Create 4 samples with 3 sensors
data = np.arange(1, 13).reshape(4, 3)

# Print the reshaped array
print("Data (4 samples × 3 sensors):")
print(data)

# Calculate the mean of each sensor (column-wise)
sensor_means = np.mean(data, axis=0)
print("\nMean of each sensor:")
print(sensor_means)

# Find the sample index with the largest value in Sensor 2 (middle column)
max_sample_index = np.argmax(data[:, 1])
print("\nIndex of sample with largest Sensor 2 value:")
print(max_sample_index)