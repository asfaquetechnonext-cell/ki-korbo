---
name: explainer-video
description: Create playable, MP4-exportable animated explainer videos as self-contained HTML artifacts across 20 visual styles (Paper Cut-Out, Stickman, Generative Particles, Documentary Collage, Kinetic Typography, Map Journey, Soft 3D Clay, Liquid Glass, Whiteboard Doodle, Data Story, Isometric Line Art, Comic Panels, Terminal & Code, Flat Vector, Retro Broadcast, Math & Equations, Risograph Print, Swiss Grid, Silhouette Story, 8-Bit Pixel Art), plus script-writing and voiceover SRT workflows. Use when the user wants an animated explainer video, motion-graphics artifact, storyboard, or explainer script.
---

# Explainer Video Creator

Build playable, 30 fps MP4-exportable animated explainer videos as self-contained HTML artifacts (with play/pause/scrub controls and Web Audio music/SFX), or generate configured prompts and scripts for them.

## Workflow

1. **Clarify or pick the style & settings** (use sensible defaults if not specified: `Flat Vector` as all-rounder, `30 seconds`, `Horizontal 16:9 (1920 × 1080)`, `Music: Enabled`, `SFX: Enabled`, `Storyboard: Disabled`, `Voiceover: Disabled`).
2. **Load the style specification**:
   - Fetch the chosen style's full prompt template from `references/prompts/<nn>-<slug>.md` using `get_skill_resources` (or run `scripts/build_prompt.py`).
   - If the user needs help writing a script or generating an SRT for voiceover timing, fetch `references/script-guide.md`.
3. **Configure the 10 template placeholders**:
   - `{{TOPIC}}`: Clear description of what the video explains.
   - `{{STORYBOARD}}`: `Enabled` (plan scene-by-scene table + preview frames and stop for approval before Stage 2) or `Disabled` (go straight to Stage 2 animation).
   - `{{VOICEOVER}}`: `Enabled — attached MP3` or `Disabled`.
   - `{{TRANSCRIPT}}`: Quoted single-line script `"..."` when voiceover + script are provided, otherwise `""`.
   - `{{SUBTITLES}}`: `Generate SRT, with optional on-screen display` (only when voiceover is enabled) or `Disabled`.
   - `{{DURATION}}`: `5`–`600` seconds formatted (e.g. `30 seconds`, `1 minute 30 seconds (90 seconds)`), or `Not used — the runtime follows the attached voiceover's actual decoded length` when voiceover is enabled.
   - `{{FORMAT}}`: `Horizontal, 16:9` or `Vertical, 9:16`.
   - `{{RESOLUTION}}`: `1920 × 1080` or `1080 × 1920`.
   - `{{MUSIC}}` / `{{SFX}}`: `Enabled` or `Disabled`.
4. **Execute or output**:
   - **If building the video directly**: follow the loaded style specification (Stage 1 storyboard if enabled, then Stage 2 self-contained `.html` artifact in `<appDataDir>/brain/<conversation-id>/` with `ArtifactMetadata` `UserFacing: true`) and include the **Player, Voiceover & Sync Timing** shell from `references/player-sync-spec.md` (audio-clock-locked playback, Load Voiceover MP3 + music ducking, Sync Timing `Set` cues, and Export MP4 opening in new tab + save modal fallback).
   - **If assembling a prompt**: run `python3 scripts/build_prompt.py --style <slug-or-index> --topic "..." [options]` or substitute the placeholders directly.

## Style Catalog (20 Styles)

| # | Slug | Style | Engine | Best For | Key Note |
|---|------|-------|--------|----------|----------|
| 1 | `paper-cut-out` | Paper Cut-Out | Canvas 2D · paper textures | How-it-works, loops, warm processes | Dense detail; great with Storyboard first |
| 2 | `stickman-explainer` | Stickman Explainer | Canvas 2D · ink strokes | Money, habits, psychology, decisions | Simple ink hands (no cartoon gloves) |
| 3 | `generative-particles` | Generative Particles | Three.js point clouds · shaders | Tool comparisons, AI, software, launches | Uses real logos or upload button |
| 4 | `documentary-collage` | Documentary Collage | Canvas 2D · paper & highlighter | Current affairs, history, business | Attach photos if real imagery needed |
| 5 | `kinetic-typography` | Kinetic Typography | Canvas 2D text engine | Tips, frameworks, hooks, arguments | Keep topic focused; tight text |
| 6 | `map-journey` | Map Journey | Canvas 2D · world map · camera | Geography, trade routes, geopolitics | Uses real map outlines when available |
| 7 | `soft-3d-clay` | Soft 3D Clay | Three.js · rounded meshes | Product features, apps, friendly tech | Heavier 3D; export in Chrome |
| 8 | `liquid-glass` | Liquid Glass | WebGL refraction shaders | App/SaaS walkthroughs, UI flows | Heaviest to render; fast machine |
| 9 | `whiteboard-doodle` | Whiteboard Doodle | Canvas 2D · stroke-by-stroke | Business concepts, training, onboarding | Fewer drawings per minute |
| 10 | `data-story` | Data Story | Canvas 2D · animated charts | Trends, comparisons, finance, stats | Never invents data; labels examples |
| 11 | `isometric-line-art` | Isometric Line Art | Three.js orthographic · lines | Systems, pipelines, logistics | Best for physical/structured flows |
| 12 | `comic-panels` | Comic Panels | Canvas 2D · ink & halftone | Character stories, case studies | Keep speech bubbles short |
| 13 | `terminal-code` | Terminal & Code | Canvas 2D · code & UI | AI tools, coding workflows, APIs | Short, readable code snippets |
| 14 | `flat-vector` | Flat Vector | SVG paths · shape morphing | Science, energy, health, general | Safest all-rounder default |
| 15 | `retro-broadcast` | Retro Broadcast | Canvas 2D · CRT & VHS pass | Tech history, nostalgia, media | Big bold text; CRT softens detail |
| 16 | `math-equations` | Math & Equations | Canvas 2D · KaTeX · curves | Math, physics, algorithms (3B1B) | One focused concept works best |
| 17 | `risograph-print` | Risograph Print | Canvas ink plates · halftones | Music, culture, editorial stories | Heavy; keep labels short |
| 18 | `swiss-grid` | Swiss Grid | Canvas 2D · modular grid | Frameworks, ratios, strategy, design | Structure over illustration |
| 19 | `silhouette-story` | Silhouette Story | Canvas 2D · layered silhouettes | Emotional/historical/brand stories | Meaning via outline, pose, light |
| 20 | `8-bit-pixel-art` | 8-Bit Pixel Art | Low-res canvas · nearest | Games, coding, playful explainers | Few, short words (chunky pixel font) |

## Bundled Resources

- `references/styles.json` — Full metadata and example topics for all 20 styles.
- `references/prompts/01-paper-cut-out.md` through `references/prompts/20-8-bit-pixel-art.md` — Complete style prompt specifications.
- `references/script-guide.md` — Prompts for building a Script Writing Style Guide, writing scripts, and generating timed `.srt` transcripts.
- `references/player-sync-spec.md` — Reusable player shell with audio-clock-locked playback, Voiceover MP3 loader + ducking, Sync Timing cue editor, and MP4 export.
- `scripts/build_prompt.py` — CLI to assemble a configured prompt from any style template.
