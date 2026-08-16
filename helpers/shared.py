import librosa
from scipy.signal import stft
from scipy.ndimage import maximum_filter
import numpy as np

def load_audio(path: str):
    audio, sample_rate = librosa.load(
        path,
        sr=44100,
        mono=True,
    )
    return audio, sample_rate


def create_spectrogram(audio, sample_rate):
    frequencies, times, matrix = stft(
        audio,
        fs=sample_rate,
        nperseg=4096,
        noverlap=2048,
    )

    magnitude = np.abs(matrix)
    
    return frequencies, times, magnitude





def find_peaks(frequencies, times, magnitude):
    threshold: float = 0.01
    neighborhood_size: int = 20
    
    mean_frequency = np.mean(frequencies)
    std_frequencies = np.std(frequencies)

    local_max = maximum_filter(
        magnitude,
        size=neighborhood_size,
    )

    detected = ( 
        (magnitude == local_max)
        & (magnitude > threshold)
    )

    frequency_indices, time_indices = np.where(detected)
    
    
    frequency_peaks = frequencies[frequency_indices]
    associated_times = times[time_indices]
    
    res =list(zip(frequency_peaks, associated_times))
    
    return res




def generate_pairs(
    peaks,
    fan_value: int = 5,
):
    
    sorted_peaks = sorted(
        peaks,
        key=lambda peak: peak[1],
    )
    
    for index, anchor in enumerate(sorted_peaks):

        targets = sorted_peaks[
            index + 1:
            index + 1 + fan_value
        ]

        for target in targets:

            delta_time = target[1] - anchor[1]

            if delta_time <= 0:
                continue

            yield (
                anchor,
                target,
                delta_time,
            )
            
            
def find_item(items, predicate):
    return next((x for x in items if predicate(x)), None)