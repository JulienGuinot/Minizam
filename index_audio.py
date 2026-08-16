import librosa
from helpers.fingerprint import create_hash
from helpers.database import Database
from helpers.shared import create_spectrogram, find_peaks, load_audio, generate_pairs
import time
import os
import numpy as np

cwd = os.getcwd()
files = os.listdir(cwd+"/songs")
basepath= cwd + "/songs/"


db = Database()
db.initialize()

hop = 2048 / 44100


print(f"Indexing {len(files)} songs")
for file in files : 
    start = time.time()
    rows =[]
    audio_path = basepath+file
    artist_name = file.split(".mp3")[0].split('--')[0]
    song_name = file.split(".mp3")[0].split('--')[1]
    song_id = db.insert_song(song_name,artist_name)
    duration = librosa.get_duration(path=audio_path)
    
    audio, sample_rate = load_audio(audio_path)
    #plot_waveform(audio, duration)
    
    frequencies, times, magnitude = create_spectrogram(audio, sample_rate)
    

    
    
    
    #plot_spectrogram(frequencies, times, magnitude)
        
    peaks= find_peaks(frequencies, times, magnitude)
    #plot_peaks(peaks)


    for pair in generate_pairs(peaks):
        anchor, target, delta_time = pair
        
        hash = create_hash(
            round(anchor[0]),
            round(target[0]),
            round(delta_time / hop)
        )
        
        rows.append((hash, song_id, anchor[1]))
        
        
    db.insert_many_fingerprints(rows)
    print(f"Indexed {song_name} - {artist_name} in {time.time() - start}s")
print("Done")