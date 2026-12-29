# Realistic visual production plan

**Style:** Photoreal documentary footage in an API manufacturing facility; clean industrial lighting; real compressor room, receiver, dryers, stainless distribution lines, filters, drains and pneumatic users. Use licensed/owned footage or original 3D renders. Do not represent stock footage as the user's own facility.

## Long video — 16:9, target 4:30–5:00

| Approx. time | Shot / camera | Narration beat | Bottom-only caption |
|---|---|---|---|
| 00:00–00:20 | Wide compressor room, slow push-in; cut to process line | Compressed air can be a product-quality risk | Compressed air bhi product risk ho sakti hai |
| 00:20–00:45 | Instrument actuator and separate process-air point-of-use | Instrument air vs process air | Har air line ka use same nahi |
| 00:45–01:10 | Utility P&ID with highlighted users | ICH Q7 utility qualification and monitoring | Product-impacting utilities qualify karo |
| 01:10–01:40 | Macro visuals: dust/particle, condensate, oil aerosol illustrative overlays | Three principal contamination groups | Particles • Moisture • Oil |
| 01:40–02:05 | Oil-free compressor exterior, then dryer and filters | Oil-free does not mean automatically clean/dry | Oil-free alone enough nahi |
| 02:05–02:35 | Receiver, auto drain, filter housings, stainless headers | Complete system design and maintenance | Compressor se point-of-use tak control |
| 02:35–03:05 | Engineer mapping use points on P&ID | Risk-based intended-use mapping | Point-of-use risk assessment |
| 03:05–03:35 | Calibrated sampling equipment, labeled sample point; no fabricated readings | Application-specific specification and testing | Limits application ke hisaab se |
| 03:35–04:05 | Qualification protocol, maintenance log, trend chart | Qualification and monitoring | Records aur trends review karo |
| 04:05–04:35 | QA/Engineering deviation review meeting | Excursion response and product impact | Alarm reset nahi, impact assessment |
| 04:35–04:55 | Pipe labels and final compressor-to-user montage | Takeaway and CTA | GMP control is more than pressure |

## Short — 9:16, 30–35 sec
1. 0–5 sec: compressor room to process line; hook.
2. 5–12 sec: close-ups of moisture drain, filter housing and piping.
3. 12–20 sec: oil-free compressor followed by dryer/filter train; explain limitation.
4. 20–28 sec: P&ID and point-of-use risk map.
5. 28–35 sec: QA review and channel CTA.

## Subtitle and audio requirements
- Burned-in captions in a consistent lower safe-area band, left aligned; never centered.
- Maximum two lines, high contrast, short phrase-level cues, avoid covering equipment details.
- SRT files are editorial timing drafts. Re-time against final TTS waveform/word boundaries before final render; do not claim synchronization until checked.
- Natural Hinglish delivery, moderate pace, clean noise floor, restrained compression and loudness normalization. No background music required; if added, keep it well below narration.
- Long video: 1920x1080, 25 fps, H.264, AAC; target CRF 22–24. Short: 1080x1920, 25 or 30 fps, H.264, AAC; target CRF 23–25. Check actual duration, audio sync, clipping and file size with ffprobe and playback before delivery.
