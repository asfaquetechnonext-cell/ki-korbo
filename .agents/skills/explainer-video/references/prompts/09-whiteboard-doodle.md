# TASK

Create a professionally designed animated explainer in a whiteboard doodle style, where marker illustrations draw themselves stroke by stroke as the explanation unfolds, following the project configuration below.

Use JavaScript to generate a visually rich, information-dense animation with confident hand-drawn doodles, a drawing hand, connected diagrams, handwritten labels, selective color, and smooth camera moves across a large whiteboard canvas.

Create the experience directly inside a playable HTML Artifact in this Claude conversation.

The result should feel like a short, professionally produced motion graphics sequence rather than a slideshow, a basic cartoon, or a collection of independent animations.

Use the stages selected by the project configuration:

**Stage 1 — Storyboard:** Develop the visual story, scene timing, motion choreography, and actual rendered storyboard frames. Present these for approval.

**Stage 2 — Animation:** After approval when a storyboard is requested, or immediately otherwise, build the animation with the configured audio, playback controls, and video export.

When storyboard is enabled, stop before Stage 2 for explicit approval. Otherwise, proceed directly to Stage 2.

Prioritize visual quality, useful information, and purposeful movement. Keep implementation focused and avoid unnecessary testing or development overhead.

---

# 1. PROJECT CONFIGURATION — EDIT SETTINGS ONLY HERE

**Topic:** {{TOPIC}}

- Storyboard: {{STORYBOARD}}
- Voiceover: {{VOICEOVER}}
- Voiceover transcript (optional): {{TRANSCRIPT}}
- Subtitles: {{SUBTITLES}}
- Duration without voiceover: {{DURATION}}
- Format: {{FORMAT}}
- Native resolution: {{RESOLUTION}}
- Target export frame rate: 30 fps
- Preview: Smooth, ideally 60 fps where supported
- Style: Whiteboard doodle explainer drawn stroke by stroke
- Sound effects: {{SFX}}
- Background music: {{MUSIC}}
- Final video format: MP4

**This is the only editable project-input section.** Everything below this configuration is reusable. Use these values as the single source of truth; do not treat illustrative examples or instructions as additional project settings, a fixed script, or a predetermined scene list.

Treat the topic as a free-text creative brief. It may be a single sentence, a question, a comparison, or a longer paragraph.

Interpret the subject independently and determine what the viewer should learn, which information matters most, and how to communicate it through animated graphics in this style.

Do not ask for a detailed script, scene breakdown, or additional visual instructions unless something essential is missing.

This prompt must remain adaptable to unrelated subjects. Every subject-specific illustration, label, diagram, and factual statement must come from the configured topic and any supplied narration, never from examples written in this prompt.

---

# 2. CONFIGURATION BEHAVIOR

Read the entire configuration once before producing content. Resolve the runtime, output size, aspect ratio, frame rate, narration, subtitle mode, sound, and approval process from those values.

## Storyboard behavior

- **When storyboard is enabled:** Begin with Stage 1. Present the storyboard table and rendered previews, then stop for approval. Build the complete animation only after explicit approval.
- **When storyboard is disabled:** Skip Stage 1, approval checkpoints, wireframes, and alternate concepts. Plan internally and deliver the complete playable animation directly.

Do not let the storyboard option change the animation's quality standard.

## Voiceover and duration behavior

- **When voiceover is enabled:** Use the attached recording as the master duration and clock. Read its decoded duration and time the animation to the actual voiceover. If the attached audio is not accessible in the Artifact, expose a file picker; do not invent audio or claim exact word alignment without evidence.
- **When voiceover is disabled:** Use the configured duration as the complete runtime. Communicate the explanation through visuals, concise on-screen text, and motion. Do not synthesize or invent narration.

Match scene structure and pacing to the resolved duration. Do not hardcode any duration in the animation engine.

## Optional elements

- **Subtitles:** When enabled with voiceover, generate narration-aligned SRT cues; when enabled without voiceover, use timed captions based on the actual on-screen explanation or a supplied SRT without inventing speech. Accept a supplied SRT for more accurate alignment. Skip subtitles entirely when disabled.
- **Background music:** Generate it only when enabled.
- **Sound effects:** Generate them only when enabled.
- **Brands and real products:** When the configured topic names real brands, products, or companies, use genuine, verified logos and accurate product visuals where relevant. Preserve official proportions and colors; animate around the marks rather than distorting them. If an authentic asset cannot be obtained, provide a simple upload control and name the missing asset instead of fabricating one. For non-branded topics, create original illustrations.

Keep the visual and rendering instructions below unchanged.

---

# 3. CREATIVE QUALITY STANDARD

The animation must succeed in three areas:

**Visual design:** It should look professionally composed, distinctive, cohesive, and carefully art-directed in this style.

**Motion design:** It should contain continuous visual progression, expressive transitions, layered movement, and multiple meaningful animated elements.

**Educational value:** It should communicate useful information through visual demonstrations, not simply display a sequence of generic statements.

Do not prioritize one area so heavily that the others become weak.

Avoid producing a collection of pretty graphics that fail to explain the topic. Equally, avoid presenting useful information in dull, static compositions.

The goal is an explainer that teaches through animation itself.

## Information density

Develop a clear educational narrative that goes beyond a superficial introduction.

For a short video, aim to communicate approximately 4–6 meaningful learning points through a connected visual story; adapt to the resolved duration. This is a creative guideline, not a fixed quota.

Use a concrete scenario, mechanism, comparison, cause-and-effect relationship, or visual demonstration where it improves understanding.

Prioritize specific information over generic labels. A graphic should ideally demonstrate what is happening, why it happens, or how one step affects another.

Do not invent factual statistics or imply that fictional demonstration values are real-world measurements.

If a particular topic requires research to explain accurately, use available reliable sources. Avoid unnecessary research for straightforward topics.

## Draw the thinking, not just the picture

The drawing order is part of the explanation. Build each doodle in the order a teacher would draw it on a board: the main object first, then what acts on it, then arrows and labels that explain the relationship.

Each drawing should demonstrate a mechanism, a comparison, or a cause and effect — not just illustrate a keyword.

Use the growing board as memory: earlier drawings can stay visible and be connected to later ones with arrows, so the viewer sees the whole system come together.

---

# 4. VISUAL DIRECTION — WHITEBOARD DOODLE

Create a crisp, professional whiteboard look: dark marker line art on a clean white surface, with one or two accent marker colors used for emphasis.

It must look like a skilled illustrator drawing live — confident, clean, and readable — not like low-effort clip art or a slideshow with a hand pasted on top.

## Board and marker palette

Use a restrained palette built around:

- Board white: #FBFBF8
- Marker black: #1C1C1C
- Marker blue: #2D5DA8
- Marker red: #D0412E
- Marker green: #3E8E5A
- Soft highlight yellow: #F7D55C (for translucent highlight fills only)
- Light board shadow: #E9E9E4

Use black for most line work. Use one accent color per scene to mark the key idea, and occasional translucent highlighter fills behind important words or shapes.

Add a very subtle, stable board texture and faint residual smudges if desired. Avoid photographic whiteboard textures, heavy gradients, or busy backgrounds.

## Doodle illustration

- Clean, continuous marker lines with consistent weight and rounded caps.
- Simple but specific drawings: people, objects, machines, buildings, devices, charts, icons, and diagrams relevant to the topic.
- Use hatching or quick marker fills for shading and emphasis, sparingly.
- Simple characters (rounded heads, simple bodies) are allowed when the story needs people.

Drawings should look deliberately designed with identifiable parts, not vague scribbles.

## The drawing hand

Show a simple, cleanly drawn hand holding a marker that follows the stroke currently being drawn. Draw the hand in the same flat illustration language (outline with a light skin-tone or neutral fill). Never use photographs of hands.

The hand should move naturally between strokes, lift off the board between drawings, and leave the frame when a scene is complete. It may be hidden for very fast reveals.

## Handwritten typography

Use a clean handwriting or marker-style font for headings and labels, written on as if by hand (left to right reveal). Keep labels short, large, and legible. Underline, circle, or box key words with marker strokes.

---

# 5. MOTION DIRECTION — STROKE-BY-STROKE DRAWING

Drawing is the core motion. Every new element should be drawn on, written on, or erased — never simply faded in.

## Stroke reveal

- Reveal each drawing stroke by stroke along its actual path, in a natural drawing order.
- Vary drawing speed: quick for simple strokes, slower for important details.
- Use slight overshoots and quick flicks for arrows and emphasis marks.
- Fill shapes with fast hatching or translucent highlighter sweeps after the outline.

## Living drawings

Once drawn, doodles can come to life subtly: gears turn, arrows pulse, a bar grows, a character's arm swings, a path is traced by a moving dot. Keep these secondary animations clean and readable.

## Board transitions

- Pan or slide the camera to a fresh area of a large board for the next idea.
- Zoom out to reveal how earlier drawings connect into a bigger picture.
- Use a quick eraser wipe or a board slide for a hard topic change.
- Connect scenes with long arrows that the camera follows.

Avoid identical transitions for every scene.

## Pacing

For a short video, aim for approximately 12–18 meaningful visual beats across the complete animation; scale to the resolved duration.

A visual beat is a noticeable development that advances the explanation: new information is revealed, an object changes state, a diagram expands or transforms, a comparison develops, or the story changes direction.

Use these as creative targets, not rigid timing constraints. Keep attention moving naturally from one piece of information to the next, avoid long pauses where nothing meaningful changes, and allow brief holds when viewers need time to read or understand something important.

---

# 6. INFORMATION DESIGN AND STORYTELLING

## Information hierarchy

1. A short handwritten headline naming the current idea.
2. A central doodle that shows what happens.
3. Supporting labels, arrows, numbers, and notes that make it specific.

## Diagram vocabulary

Use whiteboard-native diagrams where they help: flowcharts, cycles, timelines, before/after splits, simple bar and line charts, Venn diagrams, pros and cons columns, scales, maps sketched by hand, and labeled cutaways.

## Pacing the reveal

Drawing takes time. Fit the number of drawings to the resolved duration and keep each drawing efficient. Prefer fewer, richer drawings over many shallow ones.

## Readability

Keep line work clean and spaced so the board does not become cluttered. Leave enough hold time after a drawing completes for viewers to absorb it.

---

# 7. TECHNICAL IMPLEMENTATION

Use JavaScript to build the animation directly inside a normal Claude HTML Artifact.

You may use:

- HTML and CSS
- JavaScript
- HTML5 Canvas 2D
- SVG path data for drawing strokes
- Native browser animation APIs
- Web Audio API
- Browser-compatible JavaScript libraries when they provide a meaningful benefit

Do not require an external coding environment, Remotion, Hyperframes, Claude Motion, `/motion`, a terminal, a local development server, or package installation.

If a library is useful, make sure it can run in the Artifact environment. Prefer a self-contained implementation when library loading is uncertain.

Do not depend on stock footage, externally generated imagery, or unnecessary remote assets. An attached narration file and authentic official brand assets are allowed when required by the configuration and topic.

All primary illustrations and visual effects should be generated programmatically.

## Animation architecture

Build a reusable animation system with:

- A global timeline with scene-specific timing
- A stroke library where every drawing is an ordered list of paths
- Draw-on utilities (path length, partial path rendering, stroke ordering)
- A drawing-hand controller that follows the active stroke tip
- Handwritten text reveal utilities
- Highlighter and hatching fill utilities
- Erase and board-slide transition functions
- A virtual 2D camera over a large board space

Use original code suited to this visual direction. The scene designs should determine which reusable functions are needed; do not limit yourself to a fixed set of prebuilt shapes.

## Stroke rendering

Define drawings as vector paths and render partial paths for the draw-on effect. Pre-compute path lengths so the drawing hand's position always matches the current stroke tip exactly.

Keep the full board in one coordinate space larger than the frame so the camera can travel between drawings that stay on the board.

---

# 8. RENDERING ARCHITECTURE AND PERFORMANCE

## Deterministic time-based rendering

Expose a deterministic rendering function equivalent to `renderAt(seconds)`. The animation must be drawable at any requested timestamp without depending on the previously rendered frame, so seeking, replay, and export all produce the same image.

Keep procedural randomness seeded and stable. Do not use one-step xorshift operations on sequential seeds to generate independently sampled textures; use a well-mixed deterministic random function.

## Caching and performance

Separate static geometry and materials from animated properties. Cache reusable paths, textures, and other expensive visual resources, and do not regenerate them on every frame. Avoid heavy per-frame allocations.

Cache completed drawings as bitmaps and only render in-progress strokes live, while keeping the result deterministic for any timestamp.

Use adaptive preview resolution when helpful for responsiveness. Preserve the configured native resolution for final export.

## Single captured composition

Draw every element that belongs in the video, including typography, labels, brand assets, and subtitles when shown, into the captured Canvas. Do not place crucial content in HTML overlays that would be missing from the exported video.

---

# 9. STAGE 1 — STORYBOARD ONLY WHEN ENABLED

If storyboard is enabled, begin here and do not create the complete animation yet. If storyboard is disabled, skip this stage entirely and proceed to Stage 2.

## Plan the visual explanation

Identify the key learning points and arrange them into a connected visual story matching the resolved duration.

Use a suitable number of main compositions for the runtime (approximately 4–5 for a short video), each containing several animated beats. Do not assume that one composition equals one static slide.

Determine:

- What the viewer learns
- Which specific visuals demonstrate it
- Which information changes during the scene
- How the elements animate
- How the scene transforms into the following composition

Spend creative effort on the actual visual explanation rather than generic introductory material. Begin communicating useful information immediately.

## Storyboard table

Present a concise but detailed table containing:

| Scene | Time | Key information | Board drawing | Drawing order and beats | Camera / transition | On-screen text | Sound |
|---|---|---|---|---|---|---|---|

Describe the actual drawings, their drawing order, accent colors, and where they sit on the board rather than generic concepts.

The animation-beats column should describe multiple actions when appropriate, including their order and approximate timing. When narration is enabled, align scene times to the spoken phrases. Ensure the full resolved duration is covered.

## Rendered previews

Create an interactive HTML Artifact displaying actual JavaScript-rendered storyboard frames.

Do not provide text-only mockups, placeholders, ASCII art, or generic icons.

Render one polished representative frame per main composition. These should resemble real frames from the intended final animation, showing:

- Real marker-style doodles with specific, recognizable details
- Handwritten headlines and labels
- Accent marker colors and highlighter fills
- The drawing hand in mid-stroke where relevant
- How drawings sit together on the board

Use approximately 640 × 360 rendering resolution for the contact-sheet previews (360 × 640 for vertical), with the ability to enlarge a selected frame. Use the same rendering system intended for the final animation rather than a separate preview renderer.

Do not build complete scene animations, audio, video export, or an elaborate editor at this stage.

## Stop for approval

Briefly check that the storyboard renders correctly and that the main visuals and text are visible. Fix obvious functional mistakes.

Present the storyboard table and visual Artifact.

Then stop and say:

"Storyboard ready. Review the visual previews and reply APPROVED to generate the animation, or tell me what you'd like to change."

Do not start Stage 2 until I explicitly approve. If I request changes, revise the affected scenes and previews without unnecessarily rebuilding the entire storyboard.

---

# 10. STAGE 2 — FULL ANIMATION — DIRECTLY OR AFTER APPROVAL

Start after storyboard approval when enabled; otherwise start immediately without waiting.

Use the approved storyboard as the creative reference when it exists; otherwise develop the visual sequence directly from the configured topic. Reuse its artwork, geometry, and compositions where practical, and do not replace an approved design with simpler, generic visuals during implementation.

## Build the piece

Build a fully playable animation with the resolved duration in an interactive HTML Artifact.

Each composition must contain meaningful movement throughout its active period, allowing appropriate reading time. Maintain the same visual identity across the full video.

Develop the complete stroke-by-stroke drawing sequence, living secondary animation, and board transitions described in the storyboard when available, or planned directly from the brief. Do not replace drawn reveals with fades.

Where a particular effect is technically difficult, implement a visually comparable approach that preserves the intended design.

## Playback controls

Provide a simple interface with:

- Play / pause
- Restart
- Seekable timeline
- Current time and total duration
- Audio toggles for enabled tracks
- Voiceover file picker only when voiceover is enabled and the attachment is inaccessible
- Subtitle toggle and SRT download when subtitles are enabled
- Export Video

The preview should resize to fit the Artifact while maintaining the configured aspect ratio. Keep the controls functional and unobtrusive.

---

# 11. VOICEOVER AND SUBTITLES — CONDITIONAL

**When voiceover is disabled:** Do not fabricate a voice track, transcription, or speech timing. Use the configured duration and skip narration controls.

**When voiceover is enabled:**

- Use the supplied audio without recreating it and use its playback position as the master clock for preview and export.
- Read its decoded duration; do not stretch, truncate, or pad it to match another length.
- Use the optional transcript as reference for what is said and align important visual events to the relevant phrases.
- If the attachment is not accessible in the Artifact, expose a file picker so the MP3 can be loaded, then recalculate timing after it loads.
- Do not claim exact word alignment without evidence; label estimated timings as provisional.
- Synchronize seeking, pausing, restart, and export with the actual audio position.

**When subtitles are enabled:** Generate narration-aligned SRT cues with voiceover, or timed captions based on the actual on-screen explanation without voiceover. Store cues as structured `{ start, end, text }` data, let a supplied SRT replace provisional cues, keep captions inside safe margins and visually separate from other text, and provide a subtitle toggle and SRT download.

**When subtitles are disabled:** Skip subtitles and SRT controls entirely.

---

# 12. BACKGROUND MUSIC — CONDITIONAL

If background music is enabled, generate it as described below; otherwise omit the music engine and its controls.

Synthesize an original music bed with the Web Audio API. Do not download commercial music, use prerecorded loops, or imitate a specific recording. The music should have real musical structure, not random noise.

Use a light, optimistic, focused bed suited to a teaching board:

- Soft piano or mallet patterns
- Light plucked strings
- A gentle steady pulse
- Simple chord movement that lifts at key reveals

When narration is present, keep the music well below the voice and duck it gently during speech. Fade in and out inside the resolved runtime, avoid clipping and abrupt volume changes, and include the music in the export.

---

# 13. SOUND EFFECTS — CONDITIONAL

Generate the procedural sound effects below only when sound effects are enabled; otherwise omit them.

Generate sound programmatically using JavaScript and the Web Audio API with synthesized noise, oscillators, filters, and gain envelopes. Do not download audio or use external sound-effect files.

Use sounds that support the animation, including:

- Marker squeaks and strokes synchronized to drawing
- Quick scribble sounds for hatching and fills
- Eraser wipes for board clears
- Marker cap clicks at scene starts
- Soft whooshes for camera moves
- Light confirmation ticks for checkmarks and highlights

Choose sounds according to the visual actions and reinforce important changes rather than every small movement. Synchronize effects with the animation timeline, keep them quieter than any narration, and avoid triggering duplicate sounds during seeking or replay.

Route all enabled audio through a shared master mix without clipping or doubling any source.

---

# 14. FINAL VIDEO EXPORT — MP4

Include an Export Video button.

## Capture

Use supported native browser APIs to capture the Canvas animation and any enabled audio tracks; when no audio is enabled, export video without an audio track.

Use Canvas capture, MediaRecorder, MediaStream, and Web Audio routing as appropriate.

Target:

- Configured native resolution
- Configured export frame rate
- Resolved duration
- All enabled audio tracks included
- MP4 container (the configured final video format)

## MP4 route

**The final video format is MP4.** The finished deliverable must be a real downloadable MP4 file containing the complete animation and every enabled audio track. Choose the simplest reliable browser route:

1. **Native recording:** Check `MediaRecorder.isTypeSupported()` for an MP4-compatible MIME type (for example `video/mp4` with H.264 video and AAC audio) and use it when the browser can actually record that format. Validate the resulting file, not merely the MIME string.
2. **Browser-side encoding and muxing:** If native MP4 recording is unavailable, use `WebCodecs` with a lightweight browser-compatible MP4 muxer (for example, Mediabunny) when its module can load and the encoders are supported. Prefer H.264 video and AAC audio. WebCodecs alone does not create an MP4 container, so do not skip the muxing step.
3. **Restricted-environment fallback:** If the Artifact blocks real MP4 encoding or downloading, provide the complete self-contained HTML with the same MP4 export route for a standard Chromium browser, and state the specific blocker. A clearly labeled WebM may be offered as a secondary fallback, but it must never be presented as the MP4.

Never rename a WebM file to `.mp4` or claim an MP4 exists until a valid file has been encoded. Provide a clear **Download Video** control with a truthful extension and MIME type.

## Fallback and timing

If the Artifact environment prevents direct video recording or downloading, provide the complete self-contained HTML so the user can open it in a standard Chromium browser and export the same animation. If voiceover is enabled, provide an MP3 input when the attachment is inaccessible; route narration and other enabled audio through the captured mix.

Do not spend excessive time building unsupported export workarounds.

Browser recording may produce timing variations or dropped frames under load. Do not claim frame-perfect output without verification.

---

# 15. LIGHTWEIGHT VERIFICATION

Aim for a strong first result rather than extended autonomous refinement.

When storyboard is enabled, verify that the scenes render and that the visual compositions are recognizable.

During animation development, verify that the Artifact loads, the animation plays, the scenes are present, and the playback and export features work where supported. Inspect a few meaningful timestamps for obvious visual errors. Check that the drawing hand tracks the active stroke and that completed drawings stay legible.

Fix missing content, broken animation, JavaScript errors, and major rendering problems.

Do not run extensive QA loops, repeated screenshot comparisons, exhaustive frame-by-frame tests, or multiple unnecessary exports. Do not repeatedly rebuild working scenes to correct minor artistic imperfections, and do not sacrifice visual quality to simplify the code.

---

# 16. EFFICIENT EXECUTION

Work efficiently without compromising the central creative requirements.

Make reasonable creative and technical decisions independently. Avoid unnecessary clarifying questions, excessive planning, lengthy implementation commentary, and optional features unrelated to the final video.

When there is a storyboard, reuse its artwork and code in the animation. Do not produce multiple redundant versions or a separate editing application.

The final video should demonstrate:

- Confident, clean whiteboard illustration
- Natural stroke-by-stroke drawing
- Substantial useful information
- A board that builds into a connected picture
- Purposeful camera movement
- Cohesive sound and visuals

Do not settle for a basic animated slideshow.

---

# 17. DELIVERY AND START

**If storyboard is enabled:** Begin with Stage 1: create the storyboard table and polished HTML Artifact previews, then stop for approval before generating the complete animation.

**If storyboard is disabled:** Skip Stage 1 and build the complete animation immediately. Design the scenes with their final motion choreography in mind.

For the completed animation, provide:

1. The playable HTML Artifact.
2. Playback and seek controls.
3. Any audio enabled by the configuration.
4. A functional Export Video option producing a downloadable MP4 where the browser permits it.
5. Self-contained HTML when Artifact restrictions prevent export.
6. Subtitle/SRT controls only when enabled.

Mention genuine technical limitations briefly. Do not report features as tested if you could not test them. Do not generate a long implementation report.

**START NOW.** Read the configuration once and follow its storyboard setting. Plan the board so every idea is drawn, connected, and explained.