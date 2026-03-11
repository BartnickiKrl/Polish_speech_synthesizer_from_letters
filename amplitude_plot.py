from scipy.io import wavfile
import numpy as np
import matplotlib.pyplot as plt

rate, z8 = wavfile.read("z8.wav")
rate, z16 = wavfile.read("z16.wav")
z8 = [i[1].astype(int)-128 for i in z8 ]
z16 = [i[1].astype(int) for i in z16 ]

time = np.arange(0, len(z8)*1/44100, 1/44100)

fig, ax1 = plt.subplots(figsize=(15,5))

ax1.set_ylabel('Amplitude 16-bit', color='tab:red')
ax1.plot(time, z16, 'r-', linewidth=0.5, label='16-bit')
ax1.tick_params(axis='y', labelcolor='tab:red')

ax2 = ax1.twinx()
color = 'tab:blue'
ax2.set_ylabel('Amplitude 8-bit', color='tab:blue')
ax2.plot(time, z8, 'b1', markersize=5, label='8-bit')
ax2.tick_params(axis='y', labelcolor='tab:blue')

plt.title("Letter 'Z' on unsigned 8bit (20kB) and signed 16bit (40kB) comparason [44100hz]")
plt.xlabel("Time in seconds")
plt.show()