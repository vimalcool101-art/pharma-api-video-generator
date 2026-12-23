# Episode 002 — API Reactor: Animated Explainer

A newly rendered animated version replaces the earlier static-slide feel with motion throughout the sequence.

## Visual treatment
- Animated reactor vessel with a moving liquid surface.
- Rotating impeller and circulating bubbles.
- Moving tracer particles through inlet/outlet piping.
- Animated jacket-loop indicators.
- Instrumentation panel and cinematic scan/progress motion.
- Five chapters: reactor overview, agitation, jacket, instrumentation, GMP/safety.

## Outputs from this render
- Long: 40 seconds, 1280×720 (16:9).
- Short: 20 seconds, 1280×720 master animation (crop/reframe for 9:16 publishing).
- Hinglish narration was added to the local MP4 exports.

## Safety note
The on-screen values are illustrative animation graphics, not operating setpoints. This is educational content only. Actual plant operation must follow approved batch documents, validated procedures, equipment limits and site safety requirements.

## Render source
See [render.py](render.py). Requires Python, Pillow, NumPy and FFmpeg.


## Cinematic 3D rebuild

The current workflow uses Blender to create a modeled SS316L reactor with vessel heads, jacket shell, motor and gearbox, agitator shaft and impellers, baffles, manway, nozzles, sight glass, utility inlet/return piping, valves, drain, instrumentation, studio lighting and six camera views. GitHub Actions renders these views, assembles the documentary and vertical short, adds Hinglish narration and subtitles, and verifies the exported files. Illustrative geometry and values are educational visuals, not validated engineering drawings or operating instructions.
