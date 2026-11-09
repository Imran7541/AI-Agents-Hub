#!/usr/bin/env python3
"""
CineStudio HyperFrames + SFX Master Reel Generator.
Renders smooth card pop-up spring motion, slide transitions, subtle UI sound effects,
ambient tech background bed, and user's authentic 76-second voice recording.
"""

import os
import sys
import subprocess
import wave
import struct
from pathlib import Path

# Paths
ROOT_DIR = Path("/home/emran/Documents/AI-Agents-Hub").resolve()
CINE_DIR = ROOT_DIR / "hermes" / "agents" / "cinestudio"
HF_PROJECT = CINE_DIR / "hyperframes_reel"
RENDERS_DIR = CINE_DIR / "renders"
SFX_DIR = ROOT_DIR / "content" / "sfx"

USER_AUDIO_FILE = ROOT_DIR / "content" / "reels" / "user_voice.wav"
POP_SFX_FILE = SFX_DIR / "card_pop.wav"
SWOOSH_SFX_FILE = SFX_DIR / "card_swoosh.wav"
AMBIENT_BED_FILE = SFX_DIR / "ambient_tech_bed.wav"

TEMP_VIDEO = Path("/tmp/hf_raw_video.mp4")
TEMP_SFX_TRACK = Path("/tmp/master_sfx_track.wav")
FINAL_OUTPUT = RENDERS_DIR / "multiagent_motion_sfx_master_reel.mp4"

SAMPLE_RATE = 44100
TOTAL_DURATION = 76.0

SCENE_STARTS = [0.0, 7.2, 12.8, 23.0, 28.5, 33.0, 37.2, 41.5, 46.5, 50.5, 60.5]

def build_composite_sfx_track():
    """
    Creates a 76-second master SFX track with swoosh + pop sound effects
    precisely aligned at the start of each of the 8 scenes.
    """
    print("--- Building Composite SFX Track ---")
    total_samples = int(SAMPLE_RATE * TOTAL_DURATION)
    sfx_samples = [0.0] * total_samples
    
    # Read swoosh and pop samples
    def read_wav_mono(path):
        with wave.open(str(path), 'rb') as w:
            n_frames = w.getnframes()
            data = w.readframes(n_frames)
            # Unpack 16-bit PCM
            count = len(data) // 2
            return list(struct.unpack(f'<{count}h', data))
            
    swoosh_data = read_wav_mono(SWOOSH_SFX_FILE)
    pop_data = read_wav_mono(POP_SFX_FILE)
    
    # Overlay at each scene start timestamp
    for t in SCENE_STARTS:
        start_idx = int(t * SAMPLE_RATE)
        # Swoosh first
        for i, val in enumerate(swoosh_data):
            idx = start_idx + i
            if idx < total_samples:
                sfx_samples[idx] += (val / 32768.0) * 0.70
                
        # Pop offset by 0.04s for tactile snappy layered UI feel
        pop_start = start_idx + int(0.04 * SAMPLE_RATE)
        for i, val in enumerate(pop_data):
            idx = pop_start + i
            if idx < total_samples:
                sfx_samples[idx] += (val / 32768.0) * 0.85

    # Write out composite 16-bit WAV
    with wave.open(str(TEMP_SFX_TRACK), 'wb') as out_w:
        out_w.setnchannels(1)
        out_w.setsampwidth(2)
        out_w.setframerate(SAMPLE_RATE)
        
        frames = bytearray()
        for s in sfx_samples:
            # Soft clip
            clamped = max(-1.0, min(1.0, s))
            ival = int(clamped * 32767)
            frames.extend(struct.pack('<h', ival))
        out_w.writeframes(frames)
        
    print(f"✓ Composite SFX track ready: {TEMP_SFX_TRACK} ({TOTAL_DURATION}s)")

def render_hyperframes_video():
    """
    Executes HyperFrames hardware GPU beginframe rendering for the 76s GSAP composition.
    """
    print("\n--- Rendering HyperFrames Video Composition (GSAP Motion) ---")
    cmd = [
        "hyperframes", "render",
        "--fps", "30",
        "--quality", "looks",
        "-o", str(TEMP_VIDEO)
    ]
    
    # Pipe empty input to bypass rating prompt
    proc = subprocess.Popen(
        cmd,
        cwd=str(HF_PROJECT),
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )
    stdout, _ = proc.communicate(input="\n")
    
    if proc.returncode == 0 and TEMP_VIDEO.exists():
        size_mb = TEMP_VIDEO.stat().st_size / (1024 * 1024)
        print(f"✓ HyperFrames Video Rendered: {TEMP_VIDEO} ({size_mb:.2f} MB)")
        return True
    else:
        print(f"HyperFrames render failed:\n{stdout}")
        return False

def mix_final_master_reel():
    """
    Mixes video with User Voice (foreground), Ambient Bed (background -24dB),
    and Master SFX Track (UI pops/swooshes -6dB) using FFmpeg.
    """
    print("\n--- Final Master Mix: Video + User Voice + Ambient Bed + SFX ---")
    RENDERS_DIR.mkdir(parents=True, exist_ok=True)
    
    # FFmpeg filter complex:
    # [1:a] User voice: normalized and boosted (vol 1.2)
    # [2:a] Ambient bed: soft background pad (vol 0.12 = approx -24dB)
    # [3:a] SFX track: punchy UI pops (vol 0.70)
    # Mix all three into a single clean stereo master audio track
    cmd = [
        "ffmpeg", "-y",
        "-i", str(TEMP_VIDEO),
        "-i", str(USER_AUDIO_FILE),
        "-i", str(AMBIENT_BED_FILE),
        "-i", str(TEMP_SFX_TRACK),
        "-filter_complex",
        "[1:a]volume=1.25[voice];"
        "[2:a]volume=0.12[ambient];"
        "[3:a]volume=0.75[sfx];"
        "[voice][ambient][sfx]amix=inputs=3:duration=first:dropout_transition=2[aout]",
        "-map", "0:v",
        "-map", "[aout]",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "256k",
        "-shortest",
        str(FINAL_OUTPUT)
    ]
    
    res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    if res.returncode == 0 and FINAL_OUTPUT.exists():
        size_mb = FINAL_OUTPUT.stat().st_size / (1024 * 1024)
        print("\n" + "=" * 65)
        print("🎉 MASTER MOTION REEL SUCCESSFULLY COMPILED!")
        print("=" * 65)
        print(f"  • Destination : {FINAL_OUTPUT}")
        print(f"  • Resolution  : 1080x1920 (9:16 Vertical Reel)")
        print(f"  • Duration    : 76.0 Seconds (Full User Voice)")
        print(f"  • Motion      : GSAP Spring Pop & Slide (back.out(1.4))")
        print(f"  • Audio Stack : User Voice + Tactile UI SFX + Lo-Fi Ambient Bed")
        print(f"  • File Size   : {size_mb:.2f} MB")
        print("=" * 65)
        return True
    else:
        print(f"Final merge failed: {res.stderr.decode()}")
        return False

def main():
    print("=================================================================")
    print("🎬 CineStudio: Rendering Master Reel with Pop/Slide Motion & SFX")
    print("=================================================================")
    build_composite_sfx_track()
    if render_hyperframes_video():
        mix_final_master_reel()

if __name__ == "__main__":
    main()
