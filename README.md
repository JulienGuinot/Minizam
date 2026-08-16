# Minizam

A mini-Shazam written in Python, for educational purposes: recognize a song from a few seconds of recording.

> **No AI was used in the development of this project.** All the code was written by hand, to grasp an understanding of the audio fingerprinting algorithm behind Shazam.

## How it works

The phone listens to a few seconds of the song. The sound is turned into a **spectrogram**: a representation of the sound over time and frequency.

The **frequency peaks** of that spectrogram are then located:

```
frequency
   ↑
8k |       •
6k |   •       •
4k |      •
2k | •        •
   +----------------→ time
```

Some peaks are linked together to form signatures:

```
(frequency_1, frequency_2, time_delta)

hash(3200 Hz, 5100 Hz, 9 frames)
```

The time delta is stored as a whole number of spectrogram frames, not
seconds, so the same motif always hashes to the same value wherever it
occurs in the track.

A few thousand very compact hashes are enough. The database holds the same fingerprints, computed ahead of time for every song. The system looks for the song where many hashes match with the same time offset.


```
                          Minizam
                              │
              ┌───────────────┴───────────────┐
              │                               │
           INDEXING                       RECOGNITION
        (index_audio.py)                  (predict.py)
              │                               │
        read the mp3s                   read the sample
              │                               │
         spectrogram                     spectrogram
              │                               │
        energy peaks                    energy peaks
              │                               │
       pairs → hashes                  pairs → hashes
              │                               │
        write to db ──────────────────→  db lookup
                                              │
                                     score by time offset
                                              │
                                         best match
```

## Installation

```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Linux / macOS

pip install -r requirements.txt
```

`ffmpeg` must be installed on the system for `librosa` to read mp3 files.

## Usage

### 1. Index a library

Drop mp3 files into `songs/`, named `Artist--Title.mp3`:

```
songs/
  Daft Punk--Around The World.mp3
  Radiohead--Creep.mp3
```

Then:

```bash
python index_audio.py
```

Fingerprints are written to `db.sql` (SQLite database, created automatically).

### 2. Recognize a sample

```bash
python .\predict.py '.\samples\sample3 (Jump the turnstile).mp3'
```

Output:

```
Song found in 2.55 seconds:
Jump the Turnstile - Jordana
Matching score 260  -  38.98 %
```

The score is the number of hashes that agree on the same time alignment.
The percentage is that count over the total number of hashes extracted
from the sample. Below a minimum score the result is rejected and
`No matches found` is printed instead.


## Known limitations

- Peak detection uses an absolute magnitude threshold, so it is
  volume-dependent: a quiet recording yields no peaks. No handling of
  noise or compression artifacts.
- Pairing uses the next few peaks in time rather than a proper target
  zone, so many candidate pairs land in the same frame and are dropped.
- Only the exact recording that was indexed can be matched: a live
  version or a different master of the same song will not be found.

Educational project, not a product. Inspired by Avery Wang's original paper, *An Industrial-Strength Audio Search Algorithm* (2003).
