#!/usr/bin/env python3
"""
CineStudio Facebook Reel Generator - Reference Video Recreation.
Recreates the exact visual aesthetics, slide motion cards, and natural Bengali voiceover
inspired by the user's reference video (https://www.facebook.com/share/r/1A8tPZpG6X/).
"""

import os
import sys
import subprocess
import json
import time
from pathlib import Path

# Paths
ROOT_DIR = Path("/home/emran/Documents/AI-Agents-Hub").resolve()
CINE_DIR = ROOT_DIR / "hermes" / "agents" / "cinestudio"
RENDERS_DIR = CINE_DIR / "renders"
TEMP_DIR = Path("/tmp/cinestudio_reel")
RENDERS_DIR.mkdir(parents=True, exist_ok=True)
TEMP_DIR.mkdir(parents=True, exist_ok=True)

FINAL_OUTPUT = str(RENDERS_DIR / "multiagent_fb_reference_style.mp4")

# Scenes Definition
SCENES = [
    {
        "id": "scene1",
        "voice_text": "একটা এআই বা চ্যাটবট দিয়ে সব জটিল কাজ হয়ে যাবে? এটা সবচেয়ে বড় ভুল ধারণা!",
        "subtitle_html": "একটা AI দিয়ে সব? <span style='color:#ff3b30;'>ভুল ধারণা! ❌</span>",
        "badge_top": "⚡ Single AI Limitation",
        "badge_bottom": "⚠️ Context Rot & Drift",
        "badge_bottom_type": "error",
        "card_type": "browser",
        "card_title": "single-prompt.ai",
        "content_title": "Can One AI Prompt Build Everything?",
        "content_desc": "Traditional single-LLM chats forget memory, lose context, and hallucinate on large codebases.",
        "extra_badge": "❌ 1 Agent Fails"
    },
    {
        "id": "scene2",
        "voice_text": "যখনই আপনি বড় প্রজেক্টের কাজ দেবেন—কনটেক্সট রট আর কোটা লিমিটে কোড ক্র্যাশ করে!",
        "subtitle_html": "বড় প্রজেক্ট দিলে <span style='color:#ff3b30;'>কোড ক্র্যাশ! 💥</span>",
        "badge_top": "MULTIPLE MODELS REQUIRED",
        "badge_bottom": "⚠️ Quota Limit Exceeded",
        "badge_bottom_type": "warning",
        "card_type": "quota",
        "content_title": "Active LLM: Model 1",
        "content_desc": "Context Limit Reached • Token Memory Full (100%)",
        "extra_badge": "Token Window Full"
    },
    {
        "id": "scene3",
        "voice_text": "সমাধান হচ্ছে মাল্টি-এজেন্ট সোয়ার্ম! হার্মেস হাবে ৪টি স্পেশালিস্ট এজেন্ট একে অপরের সাথে টিম হিসেবে কাজ করে।",
        "subtitle_html": "সমাধান: <span style='color:#0071e3;'>Multi-Agent Swarm! 🧠⚡</span>",
        "badge_top": "HERMES AGENT HUB (24/7)",
        "badge_bottom": "🛡️ Zero-Trust Security Active",
        "badge_bottom_type": "success",
        "card_type": "swarm",
        "content_title": "Hermes Autonomous Swarm Architecture",
        "content_desc": "Sentinel-REA • CineStudio • SpecDevCore • TrendCurator",
        "extra_badge": "4 Specialized Engines"
    },
    {
        "id": "scene4",
        "voice_text": "নিজে এমন মাল্টি-এজেন্ট সিস্টেম বানাতে চান? কমেন্টে লিখুন সোয়ার্ম—আমি ফুল ব্লুপ্রিন্ট পাঠিয়ে দিচ্ছি!",
        "subtitle_html": "কমেন্টে লিখুন <span style='color:#ff3b30;'>'SWARM'</span> ব্লুপ্রিন্ট নিন! 📩",
        "badge_top": "🚀 GET FULL BLUEPRINT",
        "badge_bottom": "✓ Verified Architecture",
        "badge_bottom_type": "success",
        "card_type": "cta",
        "content_title": "Comment 'SWARM' for Full Setup",
        "content_desc": "Follow @EmranHosen for Production AI Engineering & Agent Systems.",
        "extra_badge": "Zero-Trust Ready"
    }
]

HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800;900&family=Space+Grotesk:wght@500;700&display=swap');
  
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  
  body {{
    width: 1080px;
    height: 1920px;
    background-color: #f7f8fa;
    /* Subtle Grid Background matching reference */
    background-image: 
      linear-gradient(to right, rgba(0, 0, 0, 0.05) 1px, transparent 1px),
      linear-gradient(to bottom, rgba(0, 0, 0, 0.05) 1px, transparent 1px);
    background-size: 60px 60px;
    font-family: 'Montserrat', -apple-system, sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    padding: 160px 70px 140px 70px;
    overflow: hidden;
  }}

  /* Top Category Badge */
  .top-label {{
    font-size: 26px;
    font-weight: 700;
    letter-spacing: 4px;
    color: #6e6e73;
    text-transform: uppercase;
    margin-bottom: 30px;
  }}

  /* Main Floating Window Card */
  .window-card {{
    width: 940px;
    background: #ffffff;
    border-radius: 44px;
    box-shadow: 0 35px 80px rgba(0, 0, 0, 0.12), 0 10px 25px rgba(0, 0, 0, 0.05);
    border: 1px solid rgba(0, 0, 0, 0.06);
    overflow: hidden;
    position: relative;
    padding-bottom: 50px;
  }}

  /* macOS Traffic Light Header */
  .window-header {{
    background: #fafafa;
    border-bottom: 1px solid #ededed;
    padding: 24px 34px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}

  .traffic-lights {{
    display: flex;
    gap: 12px;
  }}

  .traffic-dot {{
    width: 18px;
    height: 18px;
    border-radius: 50%;
  }}
  .dot-red {{ background: #ff5f56; }}
  .dot-yellow {{ background: #ffbd2e; }}
  .dot-green {{ background: #27c93f; }}

  .window-url {{
    background: #ffffff;
    padding: 8px 36px;
    border-radius: 14px;
    font-size: 22px;
    font-weight: 600;
    color: #48484a;
    border: 1px solid #e5e5ea;
    display: flex;
    align-items: center;
    gap: 10px;
  }}

  /* Card Body */
  .card-body {{
    padding: 60px 50px;
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
  }}

  .hero-icon {{
    font-size: 80px;
    margin-bottom: 24px;
  }}

  .card-title {{
    font-size: 46px;
    font-weight: 800;
    color: #1d1d1f;
    line-height: 1.25;
    margin-bottom: 24px;
    letter-spacing: -0.5px;
  }}

  .card-desc {{
    font-size: 28px;
    font-weight: 500;
    color: #6e6e73;
    line-height: 1.5;
    max-width: 800px;
    margin-bottom: 40px;
  }}

  /* Model Icons Row (Matching Frame 8) */
  .models-row {{
    display: flex;
    gap: 24px;
    margin-bottom: 35px;
  }}

  .model-box {{
    width: 130px;
    height: 130px;
    background: #ffffff;
    border-radius: 32px;
    border: 2px solid #e5e5ea;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-size: 44px;
    box-shadow: 0 10px 20px rgba(0,0,0,0.04);
  }}

  .model-box.active {{
    border: 4px solid #34c759;
    box-shadow: 0 12px 28px rgba(52, 199, 89, 0.25);
  }}

  .model-name {{
    font-size: 16px;
    font-weight: 700;
    margin-top: 6px;
    color: #1d1d1f;
  }}

  /* Pill Badges (Floating on bottom of card like reference) */
  .badge-floating {{
    background: #1d1d1f;
    color: #ffffff;
    font-size: 26px;
    font-weight: 700;
    padding: 16px 36px;
    border-radius: 999px;
    display: inline-flex;
    align-items: center;
    gap: 12px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.2);
    margin-top: -30px;
    z-index: 10;
  }}

  .badge-error {{
    background: #fff2f2;
    color: #d70015;
    border: 2px solid #ffb3b8;
  }}

  .badge-warning {{
    background: #fff9e6;
    color: #b25e00;
    border: 2px solid #ffe199;
  }}

  .badge-success {{
    background: #f0fdf4;
    color: #15803d;
    border: 2px solid #bbf7d0;
  }}

  /* Kinetic Subtitle at Bottom */
  .subtitle-container {{
    width: 100%;
    text-align: center;
    padding: 20px;
  }}

  .subtitle-text {{
    font-size: 54px;
    font-weight: 900;
    color: #000000;
    text-shadow: 0 4px 12px rgba(255, 255, 255, 0.9);
    line-height: 1.3;
    letter-spacing: -1px;
  }}
</style>
</head>
<body>

  <div class="top-label">{badge_top}</div>

  <div style="display: flex; flex-direction: column; align-items: center;">
    <div class="window-card">
      <div class="window-header">
        <div class="traffic-lights">
          <div class="traffic-dot dot-red"></div>
          <div class="traffic-dot dot-yellow"></div>
          <div class="traffic-dot dot-green"></div>
        </div>
        <div class="window-url">🔒 {card_title}</div>
        <div style="width: 50px;"></div>
      </div>

      <div class="card-body">
        {content_markup}
      </div>
    </div>

    <!-- Floating Pill Badge on Card Edge -->
    <div class="badge-floating badge-{badge_bottom_type}">
      {badge_bottom}
    </div>
  </div>

  <!-- Bottom Kinetic Subtitles -->
  <div class="subtitle-container">
    <div class="subtitle-text">
      {subtitle_html}
    </div>
  </div>

</body>
</html>
"""

def generate_scene_content(scene):
    card_type = scene["card_type"]
    
    if card_type == "browser":
        return f"""
          <div class="hero-icon">🤖</div>
          <div class="card-title">{scene['content_title']}</div>
          <div class="card-desc">{scene['content_desc']}</div>
          <div style="background:#f2f2f7; padding:18px 40px; border-radius:24px; font-weight:700; font-size:24px; color:#1c1c1e;">
            📦 Model Context: 128k (Exhausted)
          </div>
        """
    elif card_type == "quota":
        return f"""
          <div class="models-row">
            <div class="model-box active"><span>🧠</span><span class="model-name">Agent 1</span></div>
            <div class="model-box"><span>🛡️</span><span class="model-name">SecOps</span></div>
            <div class="model-box"><span>🎬</span><span class="model-name">Cine</span></div>
            <div class="model-box"><span>💻</span><span class="model-name">DevCore</span></div>
          </div>
          <div class="card-title">{scene['content_title']}</div>
          <div class="card-desc">{scene['content_desc']}</div>
          <!-- Progress bar -->
          <div style="width: 700px; height: 24px; background: #e5e5ea; border-radius: 999px; overflow: hidden; margin-top: 10px;">
            <div style="width: 95%; height: 100%; background: #ff3b30; border-radius: 999px;"></div>
          </div>
        """
    elif card_type == "swarm":
        return f"""
          <div class="models-row">
            <div class="model-box active" style="border-color:#0071e3;"><span>🛡️</span><span class="model-name">Sentinel</span></div>
            <div class="model-box active" style="border-color:#af52de;"><span>🎬</span><span class="model-name">Cine</span></div>
            <div class="model-box active" style="border-color:#34c759;"><span>💻</span><span class="model-name">DevCore</span></div>
            <div class="model-box active" style="border-color:#ff9500;"><span>🔭</span><span class="model-name">Scout</span></div>
          </div>
          <div class="card-title">{scene['content_title']}</div>
          <div class="card-desc">{scene['content_desc']}</div>
          <div style="background:#e8f2ff; color:#0071e3; padding:16px 40px; border-radius:24px; font-weight:700; font-size:24px;">
            ⚡ 4 Autonomous Engines Cooperating in Real-Time
          </div>
        """
    elif card_type == "cta":
        return f"""
          <div class="hero-icon">🚀</div>
          <div class="card-title">{scene['content_title']}</div>
          <div class="card-desc">{scene['content_desc']}</div>
          <div style="background:#1d1d1f; color:#ffffff; padding:24px 50px; border-radius:30px; font-weight:800; font-size:32px; box-shadow:0 15px 35px rgba(0,0,0,0.25);">
            👉 Type "SWARM" in Comments
          </div>
        """
    return ""

def render_pipeline():
    print(f"\n{CINE_DIR}")
    print("=" * 60)
    print("🎬 CineStudio: Rendering Reference-Accurate Multi-Agent Reel")
    print("=" * 60)

    scene_videos = []

    for idx, scene in enumerate(SCENES, 1):
        scene_id = scene["id"]
        print(f"\n--- Processing Scene {idx}/4: {scene_id} ---")

        # 1. Synthesize Natural Bengali Neural Voiceover
        audio_file = str(TEMP_DIR / f"{scene_id}_audio.mp3")
        print(f"Generating Bengali Voiceover (bn-BD-PradeepNeural)...")
        edge_cmd = [
            "edge-tts",
            "--voice", "bn-BD-PradeepNeural",
            "--text", scene["voice_text"],
            "--write-media", audio_file
        ]
        env = os.environ.copy()
        env["SSL_CERT_FILE"] = "/etc/ssl/certs/ca-certificates.crt"
        res = subprocess.run(edge_cmd, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        if res.returncode != 0 or not os.path.exists(audio_file):
            print(f"Error generating voice for {scene_id}")
            continue

        # Get audio duration
        probe_cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", audio_file]
        dur_str = subprocess.check_output(probe_cmd).decode().strip()
        duration = float(dur_str) + 0.6  # padding

        print(f"✓ Voiceover ready ({duration:.2f}s)")

        # 2. Render High-Resolution Frame (HTML/CSS -> 1080x1920 PNG)
        html_content = HTML_TEMPLATE.format(
            badge_top=scene["badge_top"],
            card_title=scene.get("card_title", "hermes-swarm.local"),
            content_markup=generate_scene_content(scene),
            badge_bottom=scene["badge_bottom"],
            badge_bottom_type=scene["badge_bottom_type"],
            subtitle_html=scene["subtitle_html"]
        )

        html_file = str(TEMP_DIR / f"{scene_id}.html")
        frame_file = str(TEMP_DIR / f"{scene_id}_frame.png")
        with open(html_file, "w", encoding="utf-8") as f:
            f.write(html_content)

        print("Rendering macOS Motion Slide Frame via Google Chrome Headless...")
        chrome_cmd = [
            "google-chrome",
            "--headless",
            "--disable-gpu",
            "--virtual-time-budget=2000",
            "--window-size=1080,1920",
            f"--screenshot={frame_file}",
            f"file://{html_file}"
        ]
        subprocess.run(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if not os.path.exists(frame_file):
            print(f"Failed to render frame for {scene_id}")
            continue

        # 3. Compile Scene Video (PNG + Audio -> MP4 with smooth zoom)
        scene_mp4 = str(TEMP_DIR / f"{scene_id}_rendered.mp4")
        print("Compiling scene video with subtle camera zoom & neural audio...")
        # Subtle zoompan effect: zoom slowly from 1.0 to 1.03 for lively feel
        compile_cmd = [
            "ffmpeg", "-y",
            "-loop", "1", "-i", frame_file,
            "-i", audio_file,
            "-vf", f"scale=1080:1920,zoompan=z='min(zoom+0.0003,1.03)':d={int(duration*30)}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30",
            "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k",
            "-t", str(duration),
            scene_mp4
        ]
        subprocess.run(compile_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if os.path.exists(scene_mp4):
            scene_videos.append(scene_mp4)
            print(f"✓ {scene_id} successfully compiled!")

    # 4. Concatenate All Scenes into Final Reel
    if len(scene_videos) == len(SCENES):
        print("\n--- Merging Scenes into Final Master Reel ---")
        concat_list = str(TEMP_DIR / "concat_list.txt")
        with open(concat_list, "w") as f:
            for sv in scene_videos:
                f.write(f"file '{sv}'\n")

        merge_cmd = [
            "ffmpeg", "-y",
            "-f", "concat", "-safe", "0",
            "-i", concat_list,
            "-c", "copy",
            FINAL_OUTPUT
        ]
        subprocess.run(merge_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        if os.path.exists(FINAL_OUTPUT):
            size_mb = os.path.getsize(FINAL_OUTPUT) / (1024 * 1024)
            print(f"\n🎉 SUCCESS! Master Facebook Reel Rendered!")
            print(f"  • File: {FINAL_OUTPUT}")
            print(f"  • Format: 9:16 Vertical Reel (1080x1920)")
            print(f"  • Size: {size_mb:.2f} MB")
            return True

    print("Render failed. Check logs.")
    return False

if __name__ == "__main__":
    render_pipeline()
