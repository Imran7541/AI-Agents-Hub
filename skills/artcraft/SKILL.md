---
name: artcraft
description: "AI studio, 3D scene compositing, character posing, video editing, and digital art crafting using ArtCraft (storytold/artcraft). Use when staging 3D scenes, generating AI video/images, running the ArtCraft web IDE, or building creative pipelines."
---

# ArtCraft Creative Studio Standard

**ArtCraft** (`storytold/artcraft`) is an intentional crafting engine and local studio IDE built for artists, designers, and filmmakers. It combines 2D image compositing, 3D scene staging, character posing, video editing, and generative AI pipelines (Midjourney, Sora, Fal.ai, Grok, WorldLabs).

---

## 1. Quick Launch Commands

### A. Launch ArtCraft Web Studio IDE
```bash
# Launch interactive web studio on port 5193
artcraft-web
# Or specify custom port:
artcraft-web 6200
```
Open your browser at `http://localhost:5193`.

### B. Native Desktop Compilation (Rust / Tauri v2)
```bash
cd /home/emran/Documents/setup/artcraft
./script/artcraft/unix_dev.sh
```

---

## 2. Core Capabilities

1. **Compose First, Generate Last:**
   - 3D scene staging with kitbashing, background removal, depth layering.
   - Character posing with mannequins to guide exact model generation.
   - Camera framing and lighting controls before running AI generation.

2. **Full Monorepo Architecture:**
   - `frontend/apps/artcraft`: Web/Tauri studio (React, Vite, Three.js, Zustand, Tailwind).
   - `frontend/libs/`: Video editor (`@storyteller/ui-video-editor`), 3D viewer (`@storyteller/ui-viewer-3d`), Drawing canvas (`@storyteller/ui-pagedraw`), VFX tools (`@storyteller/ui-vfx`), Soundboard (`@storyteller/soundboard`).
   - `crates/api_clients/`: Native Rust API integrations for Midjourney, Sora, Fal.ai, Grok, WorldLabs, Kinovi.
   - `crates/desktop/artcraft/`: Tauri v2 native system bridge, SQLite migrations, task queue.

3. **Craft Apps Suite Concept (Adobe Alternatives):**
   - **FilmCraft:** Premiere Pro alternative for video timeline editing.
   - **VectorCraft:** Illustrator alternative for vector graphics.
   - **PhotoCraft:** Photoshop alternative for raster editing.
   - **EffectCraft:** After Effects alternative for motion graphics & VFX.

---

## 3. Agent Integration & Automation

Agents can interact with ArtCraft by:
1. Spawning the web IDE on demand (`artcraft-web`).
2. Programmatically managing scenes and models via API client configurations.
3. Editing frontend canvas/timeline components inside `/home/emran/Documents/setup/artcraft/frontend/`.
