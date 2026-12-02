# Read one calibration recording and print basic information
from scipy.io import wavfile
path = "data/Takern-9/Takern-9/rawdev_PG-r3p2w-5D368019B2C39961_20261125T150859_c001.wav"
sample_rate, data = wavfile.read(path)
print("Sample Rate:", sample_rate)
print("Number of Samples:", len(data))
print("Duration (s):", len(data)/sample_rate)
print("Smallest Value:", data.min())
print("Largest Value:", data.max())
import numpy as np
# Convert to "full scale": int16 values go from -32768 to +32767
signal = data / 32768
# Remove any DC offset (the average should be zero)
signal = signal - signal.mean()
# RMS = the average "size" of the signal
rms = np.sqrt(np.mean(signal ** 2))
# Convert to decibels relative to full scale (dBFS)
level_db = 20 * np.log10(rms)
print("RMS level (dBFS):", round(level_db, 1))
# Read one calibration recording and print basic information
from scipy.io import wavfile
path = "data/Takern-9/Takern-9/rawdev_PG-r3p2w-129F861A2884B4C7_20261125T130220_c001.wav"
sample_rate, data = wavfile.read(path)
print("Sample Rate:", sample_rate)
print("Number of Samples:", len(data))
print("Duration (s):", len(data)/sample_rate)
print("Smallest Value:", data.min())
print("Largest Value:", data.max())
import numpy as np
# Convert to "full scale": int16 values go from -32768 to +32767
signal = data / 32768
# Remove any DC offset (the average should be zero)
signal = signal - signal.mean()
# RMS = the average "size" of the signal
rms = np.sqrt(np.mean(signal ** 2))
# Convert to decibels relative to full scale (dBFS)
level_db = 20 * np.log10(rms)
print("RMS level (dBFS):", round(level_db, 1))