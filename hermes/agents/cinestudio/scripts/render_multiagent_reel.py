#!/usr/bin/env python3
"""
CineStudio Multi-Agent Reel Renderer.
Renders a 9:16 high-retention video reel explaining how Multi-Agent Swarms work.
"""

import os
import sys
import subprocess
from pathlib import Path

RENDERS_DIR = Path("/home/emran/Documents/AI-Agents-Hub/hermes/agents/cinestudio/renders")
RENDERS_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_FILE = str(RENDERS_DIR / "how_multiagent_works_reel.mp4")

# ANSI Colors
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
BOLD = "\033[1m"
RESET = "\033[0m"

def render_reel():
    print(f"\n{BOLD}{MAGENTA}🎬 CineStudio: Rendering Multi-Agent Facebook Reel (9:16 Vertical){RESET}")
    print(f"Output: {OUTPUT_FILE}\n")

    # Construct multi-segment filter with FFmpeg
    # Duration: 24 seconds (4 distinct scenes)
    filter_complex = (
        # Scene 1: 0 - 6s (The Myth & Hook)
        "[0:v]trim=0:6,setpts=PTS-STARTPTS,"
        "drawbox=y=0:color=black@0.6:width=iw:height=ih:t=fill,"
        "drawtext=text='1 PROMPT != REAL SOFTWARE':fontsize=42:fontcolor=0xff4444:x=(w-text_w)/2:y=650,"
        "drawtext=text='Can ONE AI Do Everything?':fontsize=56:fontcolor=white:x=(w-text_w)/2:y=760,"
        "drawtext=text='BIGGEST TECH MYTH!':fontsize=48:fontcolor=0xffcc00:x=(w-text_w)/2:y=880,"
        "drawtext=text='Context Limit & Hallucinations Break Code':fontsize=32:fontcolor=0xaaaaaa:x=(w-text_w)/2:y=1000[v1];"

        # Scene 2: 6 - 12s (The Solution)
        "[0:v]trim=6:12,setpts=PTS-STARTPTS,"
        "drawbox=y=0:color=black@0.6:width=iw:height=ih:t=fill,"
        "drawtext=text='THE SECRET':fontsize=40:fontcolor=0x00f2fe:x=(w-text_w)/2:y=650,"
        "drawtext=text='MULTI-AGENT SWARM':fontsize=62:fontcolor=white:x=(w-text_w)/2:y=760,"
        "drawtext=text='Specialized AI Squad Working Together':fontsize=36:fontcolor=0x00ff88:x=(w-text_w)/2:y=890,"
        "drawtext=text='Like a Complete Tech Company':fontsize=32:fontcolor=0xcccccc:x=(w-text_w)/2:y=1000[v2];"

        # Scene 3: 12 - 18s (Hermes Swarm Breakdown)
        "[0:v]trim=12:18,setpts=PTS-STARTPTS,"
        "drawbox=y=0:color=black@0.6:width=iw:height=ih:t=fill,"
        "drawtext=text='HERMES 4 ENGINES':fontsize=48:fontcolor=0xffaa00:x=(w-text_w)/2:y=550,"
        "drawtext=text='1. Sentinel-REA (Security & Hacking)':fontsize=36:fontcolor=0xff5555:x=(w-text_w)/2:y=700,"
        "drawtext=text='2. CineStudio (Video & Motion)':fontsize=36:fontcolor=0xff55ff:x=(w-text_w)/2:y=800,"
        "drawtext=text='3. SpecDevCore (Software & TDD)':fontsize=36:fontcolor=0x55ffff:x=(w-text_w)/2:y=900,"
        "drawtext=text='4. TrendCurator (AI Scout)':fontsize=36:fontcolor=0x55ff55:x=(w-text_w)/2:y=1000[v3];"

        # Scene 4: 18 - 24s (Zero-Trust & CTA)
        "[0:v]trim=18:24,setpts=PTS-STARTPTS,"
        "drawbox=y=0:color=black@0.6:width=iw:height=ih:t=fill,"
        "drawtext=text='ZERO-TRUST SECURITY':fontsize=44:fontcolor=0x00ff88:x=(w-text_w)/2:y=650,"
        "drawtext=text='Always Asking Operator Approval':fontsize=32:fontcolor=white:x=(w-text_w)/2:y=750,"
        "drawtext=text='Want This Architecture?':fontsize=52:fontcolor=0xffcc00:x=(w-text_w)/2:y=880,"
        "drawtext=text='Comment SWARM to get Blueprint!':fontsize=40:fontcolor=white:x=(w-text_w)/2:y=1020,"
        "drawtext=text='Follow @EmranHosen for AI Engineering':fontsize=30:fontcolor=0x00f2fe:x=(w-text_w)/2:y=1140[v4];"

        # Concatenate scenes
        "[v1][v2][v3][v4]concat=n=4:v=1:a=0[outv]"
    )

    cmd = [
        "ffmpeg", "-y",
        "-f", "lavfi", "-i", "color=c=0x060810:s=1080x1920:d=24",
        "-f", "lavfi", "-i", "sine=frequency=220:duration=24",
        "-filter_complex", filter_complex,
        "-map", "[outv]",
        "-map", "1:a",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "fast",
        "-c:a", "aac", "-b:a", "128k",
        "-shortest",
        OUTPUT_FILE
    ]

    print("Running FFmpeg rendering pipeline...")
    res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

    if res.returncode == 0 and os.path.exists(OUTPUT_FILE):
        size_mb = os.path.getsize(OUTPUT_FILE) / (1024 * 1024)
        print(f"\n{GREEN}✓ Reel successfully rendered!{RESET}")
        print(f"  • File: {BOLD}{OUTPUT_FILE}{RESET}")
        print(f"  • Resolution: 1080x1920 (9:16 Vertical Reel format)")
        print(f"  • Duration: 24 Seconds | Size: {size_mb:.2f} MB")
        return True
    else:
        err = res.stderr.decode("utf-8", errors="ignore")
        print(f"{YELLOW}Warning during rendering: {err[:200]}{RESET}")
        return False

if __name__ == "__main__":
    render_reel()
