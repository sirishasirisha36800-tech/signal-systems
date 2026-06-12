import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# 1. Define time axis
t = np.linspace(0, 1, 1000)  # 1 second, 1000 points

# 2. Generate signals
f1 = 5  # frequency in Hz
f2 = 10
x1 = np.sin(2 * np.pi * f1 * t)       # sine wave 1
x2 = np.cos(2 * np.pi * f2 * t)       # cosine wave 2

# Combine signals
x = x1 + x2

# 3. Plot the signals
plt.figure(figsize=(10, 4))
plt.plot(t, x1, label='5 Hz Sine')
plt.plot(t, x2, label='10 Hz Cosine')
plt.plot(t, x, label='Combined Signal', linestyle='--')
plt.xlabel('Time [s]')
plt.ylabel('Amplitude')
plt.title('Time-Domain Signals')
plt.legend()
plt.grid(True)
plt.show()

# 4. Fourier Transform (frequency analysis)
X_f = np.fft.fft(x)
freq = np.fft.fftfreq(len(t), t[1]-t[0])

plt.figure(figsize=(10,4))
plt.stem(freq[:len(freq)//2], np.abs(X_f)[:len(freq)//2], use_line_collection=True)
plt.xlabel('Frequency [Hz]')
plt.ylabel('Magnitude')
plt.title('Frequency Spectrum')
plt.grid(True)
plt.show()

# 5. Filtering example: Low-pass filter
b, a = signal.butter(4, 8, 'low', fs=1000)  # 8 Hz cutoff
y = signal.filtfilt(b, a, x)

plt.figure(figsize=(10,4))
plt.plot(t, x, label='Original Signal')
plt.plot(t, y, label='Low-pass Filtered', linewidth=2)
plt.xlabel('Time [s]')
plt.ylabel('Amplitude')
plt.title('Signal Filtering')
plt.legend()
plt.grid(True)
plt.show()
