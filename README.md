# tiktok-studio

Daily TikTok explainers about the things nobody tells you: little-known studies about everyday life, and parts of history that went unwritten or unexplained. Vox-inspired: maps, archive textures, clear narration, one big idea per video.

> Status: **brainstorming**. Nothing here generates media yet. Decisions are logged in [docs/decisions.md](docs/decisions.md).

## The daily pipeline

| # | Stage | Lead specialist | Output |
|---|-------|-----------------|--------|
| 1 | Idea and angle | Hook and Growth Strategist | Topic, the one surprising claim, 3 hook options |
| 2 | Research and fact-check | Research and Fact-Checker | 2+ primary sources per claim, saved in `episodes/<date>/sources.md` |
| 3 | Script | Generative AI Prompt Engineer | 30 to 60s script with timing marks and a voice-style note for Gemini |
| 4 | Voiceover | AI Audio and Voice Specialist | Saiful records it in Google AI Studio (Gemini TTS) |
| 5 | Visual plan | AI Creative Technologist | Shot list: maps, archive, green-screen moments, B-roll |
| 6 | Assets | Image and Video Generation Specialists | Stills, clips, green screens, maps |
| 7 | Edit and motion | Animation and Motion Graphics Specialist | Cinetic / HyperFrames composition, captions, SFX |
| 8 | QA | Content Quality and Evaluation Specialist | Checklist pass: facts, captions, audio levels, rights, AI label |
| 9 | Publish | Workflow Automation Specialist | Caption, hashtags, posting time, AI-generated label on |

The AI Agent Developer owns the glue: turning stages that repeat every day into scripts and agent skills in this repo.

## Setup

Needs Python 3.10+, Node 20+ and FFmpeg. On Windows, run these in WSL (Ubuntu).

```bash
scripts/setup.sh   # Python tools in .venv, HyperFrames via npm
scripts/check.sh   # confirms every tool loads; generates nothing
```

Installed: Cinetic skill (`.claude/skills/cinetic-studio`), HyperFrames, faster-whisper, WhisperX, rembg, auto-editor, ffmpeg-normalize, pyalex, plus Cinetic's Python extras. Whisper and rembg download their model weights on first use.

## Repo layout

```
brand/         Brand bible: fonts, colours, caption style, pacing, voice style
specialists/   One brief per specialist role (what they check, what they hand off)
templates/     Reusable compositions (intro, map move, archive card, caption track)
docs/          Workflow notes, tool arsenal, licensing rules, decisions
episodes/      One folder per video: script, sources, assets list, final render notes
```

## Rules that don't bend

1. Every factual claim cites a source before it is voiced.
2. Only sounds, music and footage whose licence allows commercial TikTok use. See [docs/licensing.md](docs/licensing.md).
3. TikTok's "AI-generated content" label is turned on for every post that uses AI visuals or voice.
4. Keep a 5 to 7 video buffer so daily posting never stalls.
