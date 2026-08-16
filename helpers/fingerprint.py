from dataclasses import dataclass
import hashlib

@dataclass(frozen=True)
class Fingerprint:
    hash: str
    time_offset: int
    

def create_hash(
    freq1: int,
    freq2: int,
    delta: int,
) -> str:

    value = (
        f"{freq1}:"
        f"{freq2}:"
        f"{delta}"
    )

    return hashlib.sha1(
        value.encode()
    ).hexdigest()[:20]
    
    