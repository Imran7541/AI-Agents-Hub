#!/usr/bin/env python3
"""
Generate professional UI sound effects (pop, swoosh, ambient bed)
using pure Python standard library (wave, struct, math, random).
"""

import math
import struct
import wave
import random
from pathlib import Path

SFX_DIR = Path("/home/emran/Documents/AI-Agents-Hub/content/sfx")
SFX_DIR.mkdir(parents=True, exist_ok=True)

SAMPLE_RATE = 44100

def create_card_pop(filepath: Path):
    """
    Synthesizes a silky modern tech UI 'pop' sound:
    Quick pitch rise from 320 Hz to 850 Hz over 20ms,
    then exponential decay to 220 Hz over 120ms.
    """
    duration = 0.14  # seconds
    num_samples = int(SAMPLE_RATE * duration)
    
    with wave.open(str(filepath), 'wb') as wav:
        wav.setnchannels(1)  # mono
        wav.setsampwidth(2)  # 16-bit
        wav.setframerate(SAMPLE_RATE)
        
        frames = bytearray()
        phase = 0.0
        
        for i in range(num_samples):
            t = i / SAMPLE_RATE
            
            # Frequency curve
            if t < 0.025:
                # Fast upward sweep
                freq = 320.0 + (850.0 - 320.0) * (t / 0.025)
            else:
                # Downward settle with exponential decay
                prog = (t - 0.025) / (duration - 0.025)
                freq = 850.0 * math.exp(-3.5 * prog)
            
            phase += 2.0 * math.pi * freq / SAMPLE_RATE
            
            # Envelope
            if t < 0.01:
                env = t / 0.01
            else:
                env = math.exp(-18.0 * (t - 0.01))
            
            # Fundamental + subtle warm harmonic
            sample = 0.85 * math.sin(phase) + 0.15 * math.sin(phase * 2.0)
            val = int(sample * env * 32767 * 0.75)
            val = max(-32768, min(32767, val))
            frames.extend(struct.pack('<h', val))
            
        wav.writeframes(frames)
    print(f"✓ Generated {filepath.name} ({duration}s)")

def create_card_swoosh(filepath: Path):
    """
    Synthesizes an airy, elegant card slide/whoosh sound:
    Filtered noise + gentle sine sweep from 250 Hz to 650 Hz with smooth attack/decay.
    """
    duration = 0.28  # seconds
    num_samples = int(SAMPLE_RATE * duration)
    
    with wave.open(str(filepath), 'wb') as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(SAMPLE_RATE)
        
        frames = bytearray()
        phase = 0.0
        
        for i in range(num_samples):
            t = i / SAMPLE_RATE
            
            # Smooth bell curve envelope
            norm_t = t / duration
            env = math.sin(math.pi * norm_t) ** 2.2
            
            # Frequency sweep
            freq = 240.0 + 380.0 * math.sin(math.pi * norm_t)
            phase += 2.0 * math.pi * freq / SAMPLE_RATE
            
            # Gentle soft noise component
            noise = (random.random() * 2.0 - 1.0) * 0.25
            sample = 0.75 * math.sin(phase) + noise
            
            val = int(sample * env * 32767 * 0.55)
            val = max(-32768, min(32767, val))
            frames.extend(struct.pack('<h', val))
            
        wav.writeframes(frames)
    print(f"✓ Generated {filepath.name} ({duration}s)")

def create_ambient_tech_bed(filepath: Path, duration: float = 76.0):
    """
    Synthesizes a lush, calming ambient chord progression (Cmaj9 - Am7 - Fmaj7 - Gsus4)
    at 44.1kHz stereo, designed to sit gently under dialogue at -26dB without masking speech.
    """
    num_samples = int(SAMPLE_RATE * duration)
    
    # Chord frequencies (Hz)
    chords = [
        [130.81, 164.81, 196.00, 246.94, 293.66],  # Cmaj9 (C3, E3, G3, B3, D4)
        [110.00, 130.81, 164.81, 196.00, 220.00],  # Am7 (A2, C3, E3, G3, A3)
        [87.31, 130.81, 174.61, 220.00, 261.63],   # Fmaj7 (F2, C3, F3, A3, C4)
        [98.00, 146.83, 196.00, 261.63, 293.66],   # Gsus4 (G2, D3, G3, C4, D4)
    ]
    chord_len = 9.5  # seconds per chord (4 chords * 9.5s = 38s, loops 2 times for 76s)
    
    with wave.open(str(filepath), 'wb') as wav:
        wav.setnchannels(2)  # stereo
        wav.setsampwidth(2)
        wav.setframerate(SAMPLE_RATE)
        
        frames = bytearray()
        phases_l = [0.0] * 5
        phases_r = [0.0] * 5
        
        for i in range(num_samples):
            t = i / SAMPLE_RATE
            chord_idx = int((t % (len(chords) * chord_len)) / chord_len)
            chord = chords[chord_idx]
            
            # Subtle breathing LFO
            lfo = 0.85 + 0.15 * math.sin(2.0 * math.pi * 0.25 * t)
            
            sample_l = 0.0
            sample_r = 0.0
            
            for note_i, freq in enumerate(chord):
                # Detune slightly for lush stereo chorusing
                freq_l = freq * (1.0 - 0.0015 * (note_i + 1))
                freq_r = freq * (1.0 + 0.0015 * (note_i + 1))
                
                phases_l[note_i] += 2.0 * math.pi * freq_l / SAMPLE_RATE
                phases_r[note_i] += 2.0 * math.pi * freq_r / SAMPLE_RATE
                
                # Soft sine wave harmonics
                w_l = math.sin(phases_l[note_i]) + 0.2 * math.sin(phases_l[note_i] * 2.0)
                w_r = math.sin(phases_r[note_i]) + 0.2 * math.sin(phases_r[note_i] * 2.0)
                
                amp = (1.0 / (note_i + 1)) * 0.28
                sample_l += w_l * amp
                sample_r += w_r * amp
            
            # Master volume: quiet ambient bed
            val_l = int(sample_l * lfo * 32767 * 0.12)
            val_r = int(sample_r * lfo * 32767 * 0.12)
            
            val_l = max(-32768, min(32767, val_l))
            val_r = max(-32768, min(32767, val_r))
            
            frames.extend(struct.pack('<hh', val_l, val_r))
            
        wav.writeframes(frames)
    print(f"✓ Generated {filepath.name} ({duration}s ambient bed)")

if __name__ == "__main__":
    pop_file = SFX_DIR / "card_pop.wav"
    swoosh_file = SFX_DIR / "card_swoosh.wav"
    ambient_file = SFX_DIR / "ambient_tech_bed.wav"
    
    create_card_pop(pop_file)
    create_card_swoosh(swoosh_file)
    create_ambient_tech_bed(ambient_file, duration=76.0)
