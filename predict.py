from helpers.database import Database
import sys
from helpers.shared import load_audio, create_spectrogram, find_peaks, generate_pairs
from helpers.fingerprint import create_hash
from helpers.database import Database
import time
from collections import Counter

try : 
    sample_path = sys.argv[1]
    
except :
    print("Missing required input, exiting...")
    sys.exit(0) 
     
    
start = time.time()
hop = 2048 / 44100
    
    
audio, sample_rate = load_audio(sample_path)
frequencies, times, magnitude = create_spectrogram(audio, sample_rate)

peaks = find_peaks(frequencies, times, magnitude)
db = Database()


hashes = []
votes = Counter()

for pair in generate_pairs(peaks):
    
    anchor, target, delta_time = pair

    
    hash = create_hash(
        round(anchor[0]),
        round(target[0]),
        round(delta_time / hop)
    )
    
    
    hashes.append(hash)
    results = db.lookup_hash(hash)
        
    
    for result in results : 
        song_id = result[1]
        db_anchor_time = result[2]
        offset = round((db_anchor_time - anchor[1]) / hop)
        votes[(song_id,offset)] += 1
        
    
    

if not hashes or len(hashes) == 0 :
    print("Unable to create hashes from sample")
    sys.exit(0)
    
(song_id, _), score = votes.most_common(1)[0]   
treshold = 0.05 * len(hashes) # 5% hashes matching
percentage = round((score / len(hashes) * 100), 2)
if (score < treshold) :
    print("No matches found with enough confidence")
    sys.exit(0)


song = db.get_song_by_id(song_id)
print(
    f"\nSong found in {round(time.time() - start, 2)} seconds:\n"
    f"{song[1]} - {song[2]}"
)
print("Matching score", score," - ",percentage, "%" "\n" )
        

    
    