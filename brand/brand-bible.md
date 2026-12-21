# Footnoted: brand bible (draft v0.3)

**Channel name:** Footnoted. The stuff history left in the footnotes.

Built from a shot-by-shot study of two references (2026-12-21):
- **Vox, "One state fixed gerrymandering. Here's how."** (VRtwUd0jwZA): the look.
- **Phil Edwards, "Why Reebok is called Reebok"** (Short, CtCB_zBjHvo): the vertical pacing, humour and payoff.

Plus the creators in docs/inspirations.md.

## Format
- 1080 × 1920, 30 fps, 45 to 60 s (Phil's Short: 57 s).
- Structure (from the Reebok Short):
  1. **Hook, 0 to 2 s:** motion + the question out loud ("OK, so have you ever wondered why…?").
  2. **Backstory:** where it started.
  3. **Complication:** the obvious answer was wrong / blocked.
  4. **Discovery:** the obscure source that cracks it.
  5. **Visual proof:** show the hidden detail in something the viewer has seen a million times.
  6. **Dad joke + out.** No outro filler.
- One question per video.

## Look: "explainer on paper"
- **Paper base:** #F2F0EC with subtle newsprint grain.
- **Ink:** #1A1A1A.
- **Accent:** warm coral #D96B43, only for the thing that matters.
- **Highlighter:** yellow marker swipes over quotes, laws and documents.
- **Secondary (data only):** blue #2A5CAD, red #C23B3B, purple #6A388F.
- **Alternate card background** (Phil style, for playful beats): warm speckled yellow/orange with soft pink and teal blob borders.
- **Archive:** two treatments. (a) rectangular "clipping" card with a soft shadow (rgba(0,0,0,0.15)), or (b) a cut-out (rembg) that pops or slides in. Full-bleed 9:16 for video B-roll.
- **Maps:** cream land with fine grain, soft grey borders, focus region filled solid; slow push-in / pan on old maps.
- **Data:** dot-grid and number-line animations with small "pop" ticks.

## Type
- **Headlines / chapter cards:** **Playfair Display Bold** (decided).
- **Labels, lower thirds:** sans, medium (candidate: Inter / Public Sans). Lower-third tag = coral bar + white text.
- **Captions:** uppercase geometric sans, dark ink in **white rectangular boxes**, 1 to 3 short lines, centred in the lower-middle TikTok safe zone, synced word-for-word (WhisperX). The spoken key word turns coral. **No sound-description captions.**

## Motion and pacing
- Picture changes every **1.5 to 3 s** (Vox long-form runs 2.5 to 4 s; we go faster for TikTok).
- **Hard cuts** on narration beats, no flashy wipes. Energy comes from pace, pops and slides.
- **Elimination gag:** rapid list ("Lion. Tiger. Puma.") with a big red X stamping on each, about 1 s per item.
- Cutouts pop/slide in with an ease-out settle.

## Sound
- **Narration** (Gemini, Google AI Studio): "sultry nature-documentary" parody. Low, breathy, gravelly, half-whispered, warm and conspiratorial, conversational pace with long savouring pauses, occasional voice crack on the twist. Saiful's brief: sultry, whispery, sensual, coarse, documentary-narrator gravitas. Double act (locked): **Sami** narrates, **Achernar** is a bubbly adult anime-style sidekick who reacts. Style prompts in docs/voice.md. Expression tags in docs/voice.md.
- **Music:** low lo-fi / ambient electronic bed, ducked under the voice.
- **Meme SFX (myinstants):** whoosh on entrances, pop/paper on graphics, stamp/impact on red X, a meme sting on the twist; themed sounds for subjects (growl, meow). About 1 meme sting per 5 s max. Log each in credits.md.
- **Dad joke** at the end with a rimshot.
- **Loudness:** about -14 LUFS (ffmpeg-normalize).

## Host (decided 2026-12-21)
**Faceless.** Voice only (Gemini). Where the references cut to a host, we cut to a CreatorSet green-screen meme reaction, a cut-out pop-in, or a prop/object shot. Phil's "drop into frame" hook becomes the subject object or a meme reaction dropping in with a whoosh.

## Green screen (CreatorSet)
- Meme reaction overlays on the twist, 1 to 2 per video.

## Still to decide
- TikTok handle (check @footnoted availability)
- Caption font: Inter proposed
- Gemini voice name and style prompt
