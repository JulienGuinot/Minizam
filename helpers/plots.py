import matplotlib.pyplot as plt
import numpy as np



def plot_waveform(audio, duration) :
    plt.figure(figsize=(12, 6))
    
    
    t= np.linspace(0, duration, len(audio))    
    plt.plot(t, audio)
    
    plt.xlabel("Time")
    plt.ylabel("Amplitude")
    
    plt.show()
    
    

def plot_spectrogram(frequencies, times, magnitude):
    plt.figure(figsize=(12, 6))
    
    plt.pcolormesh(
        times,
        frequencies,
        20 * np.log10(magnitude + 1e-10),
        shading="auto",
    )

    plt.xlabel("Time")
    plt.ylabel("Frequency")
    plt.title("Spectrogram")

    plt.show()


def plot_peaks(peaks):
    
    
    frequencies, times = zip(*peaks)
    plt.figure(figsize=(12, 6))

    plt.scatter(
        times,
        frequencies,
        s=15,
        alpha=0.7,
    )

    plt.xlabel("Time (s)")
    plt.ylabel("Frequency (Hz)")
    plt.title("Detected frequency peaks")

    plt.grid(alpha=0.2)
    plt.tight_layout()
    plt.show()
        