---
name: openmontage
description: Autonomous agentic video production studio using OpenMontage (calesthio/openmontage). Use when creating AI videos, documentaries, animated explainers, 3D worlds, Remotion/HyperFrames compositions, video editing, voiceover generation, motion graphics, or living storyboard inspection with Backlot.
tools: Bash, Read, Write, Grep, Glob
---

# OpenMontage Video Production Studio

OpenMontage is an open-source, agentic video production system that turns the AI assistant into a full-scale video production studio.

Studio Location: `/home/emran/Documents/setup/openmontage`
Python Runtime: `/home/emran/Documents/setup/openmontage/.venv/bin/python`

---

## 1. Rule Zero — All Production Goes Through a Pipeline

Every video production request MUST follow pipeline-based orchestration:
1. **Identify Pipeline:** Select from `pipeline_defs/<pipeline>.yaml`.
2. **Read Manifest:** Review `pipeline_defs/<name>.yaml` for stages and required quality gates.
3. **Capability Preflight:** Check active tool envelope and provider keys.
4. **Stage Execution:** Read stage director skills in `skills/pipelines/<pipeline>/<stage>-director.md`.
5. **Layer 3 Technology Skills:** Read corresponding skills in `.agents/skills/<tech>/SKILL.md` before tool calls.

---

## 2. Standard Pipelines (`pipeline_defs/`)

| Pipeline | Definition | Description |
|---|---|---|
| **`animated-explainer`** | `pipeline_defs/animated-explainer.yaml` | 2D/3D explainers, Remotion, HyperFrames, kinetic text |
| **`documentary-montage`**| `pipeline_defs/documentary-montage.yaml`| Real footage from Pexels, Pixabay, open archives, elegiac score |
| **`cinematic`**          | `pipeline_defs/cinematic.yaml`          | Veo, Sora 2, Kling, MiniMax, LTX cinematic trailers |
| **`animation`**          | `pipeline_defs/animation.yaml`          | Three.js, Manim, Lottie, Remotion, GSAP multi-engine |
| **`character-animation`**| `pipeline_defs/character-animation.yaml`| SVG character rigging, pose libraries, action timelines |
| **`avatar-spokesperson`**| `pipeline_defs/avatar-spokesperson.yaml`| HeyGen, SadTalker, Kling avatar presenter |
| **`clip-factory`**       | `pipeline_defs/clip-factory.yaml`       | Mass short-form clips (TikTok, Reels, Shorts) |
| **`screen-demo`**        | `pipeline_defs/screen-demo.yaml`        | Synthetic screen recordings, Playwright, product walkthroughs |
| **`podcast-repurpose`**  | `pipeline_defs/podcast-repurpose.yaml`  | Audio-to-video with animated waveforms and word-level captions |
| **`localization-dub`**   | `pipeline_defs/localization-dub.yaml`   | Multilingual dubbing, WhisperX timestamps, Azure TTS, lip-sync |

---

## 3. Quick Capability Audit & Discovery

Discover currently available tools, VRAM, and models:
```bash
cd /home/emran/Documents/setup/openmontage
.venv/bin/python -c "from tools.tool_registry import registry; import json; registry.discover(); print(json.dumps(registry.support_envelope(), indent=2))"
```

Inspect capability catalog (TTS, Video Generation, Image Generation):
```bash
.venv/bin/python -c "from tools.tool_registry import registry; import json; registry.discover(); print(json.dumps(registry.capability_catalog(), indent=2))"
```

---

## 4. Backlot Living Storyboard

Monitor productions in real-time or replay runs:
```bash
# Open library showing all projects
.venv/bin/python -m backlot open

# Open a specific production board
.venv/bin/python -m backlot open <project-id>

# Run backlot simulation
.venv/bin/python scripts/backlot_simulate_run.py
```

---

## 5. Composition Runtimes

- **Remotion:** Located in `remotion-composer/`. Run `npx remotion preview` or render with `npx remotion render`.
- **HyperFrames:** Vendored HTML/CSS/GSAP composition runtime for kinetic typography and music-to-video synchronization.
- **FFmpeg & Audio:** Full local post-processing, color grading, WhisperX word-level subtitle alignment.
