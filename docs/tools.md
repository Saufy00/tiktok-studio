# Tool arsenal (proposed, nothing installed yet)

Pick per need; don't install everything.

## Core engine
| Tool | For | Notes |
|------|-----|-------|
| [Cinetic](https://github.com/Leonxlnx/cinetic) (`cinetic-studio` skill) | Agent-directed motion design: script, animate, score, check | MIT. Needs Python 3.10+ and FFmpeg. Built for launch films, so we adapt it to explainers. Its sound catalogue links have their own licences. |
| HyperFrames | HTML-based video compositions | Already used for the last render; good for caption tracks and Vox-style cards |
| Remotion + [template-tiktok](https://github.com/remotion-dev/template-tiktok) | React video, word-highlight captions out of the box | Free for individuals and small teams; check licence if the business grows |
| FFmpeg | Encoding, chroma key (`chromakey`/`colorkey`), audio mixing (`amix`, `sidechaincompress`), loudness (`loudnorm`) | The workhorse under everything |

## Captions and word timing
| Tool | For |
|------|-----|
| WhisperX or faster-whisper | Word-level timestamps from the Gemini voiceover, so captions land on each word |
| Remotion caption elements / HyperFrames caption track | Rendering the animated captions |

## Green screens and compositing
| Tool | For |
|------|-----|
| FFmpeg `chromakey` + `despill` | Keying creatorset clips onto our scenes |
| rembg / background-removal models | Cutting out archive photos and people for "paper cut-out" Vox looks |

## Vox-style maps, archive and texture
| Tool | For |
|------|-----|
| Natural Earth data + d3-geo or MapLibre | Animated maps, borders, zoom-ins |
| Wikimedia Commons, Library of Congress, Internet Archive (Prelinger) | Public-domain archive photos and film |
| Paper/grain/scan overlays (self-made or licensed) | The Vox paper texture |

## Sound
| Source | For |
|--------|-----|
| Pixabay sound effects, Freesound (CC0 filter) | Commercially safe SFX |
| vidIQ sound-effect search/generation (already connected) | Generated or library SFX |
| TikTok Commercial Music Library | Music beds that are cleared for TikTok |

## Research and fact-check
| Tool | For |
|------|-----|
| OpenAlex, Semantic Scholar, Crossref APIs | Finding the actual study, citation counts, DOIs |
| Retraction Watch database | Making sure a "study" wasn't retracted |
| Wikipedia → primary sources | Starting point for history, never the final citation |

## Growth and publishing
| Tool | For |
|------|-----|
| vidIQ (connected) | TikTok trends, outlier videos, own-post analytics, trending sounds, drafting posts |
| TikTok Content Posting API | Direct publishing later; needs an approved developer app |

## Picked from GitHub (searched 2026-12-21)

Stars and licences as of today. ✅ = recommended, 🔍 = try first, ⚠️ = reference only.

| Repo | ★ | Licence | What it does for us |
|------|---|---------|---------------------|
| ✅ [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 111k | Apache-2.0 | HTML-to-video engine we already rendered with; agent-friendly |
| ✅ [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | | MIT | Motion-design skill: direct, animate, score, check |
| ✅ [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | 27.7k | MIT | Fast transcription of the Gemini voiceover |
| ✅ [m-bain/whisperX](https://github.com/m-bain/whisperX) | 27k | BSD-2 | Precise word-level timestamps, so captions and SFX hit the exact word |
| ✅ [danielgatis/rembg](https://github.com/danielgatis/rembg) | 26.3k | MIT | Cut out archive photos and people for the Vox paper cut-out look |
| ✅ [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | 6.5k | Unlicense | Auto-trims silences so the pace stays TikTok-tight |
| ✅ [slhck/ffmpeg-normalize](https://github.com/slhck/ffmpeg-normalize) | 1.6k | MIT | Evens out voice, meme SFX and music to TikTok loudness |
| ✅ [J535D165/pyalex](https://github.com/J535D165/pyalex) | 440 | MIT | Pulls the real study (DOI, citations) from OpenAlex for fact-checks |
| 🔍 [wp-a/nature-academic-search](https://github.com/wp-a/nature-academic-search) | 446 | MIT | Agent skill + MCP for literature search and citation verification |
| 🔍 [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) | 4.1k | unclear | Curated list of video skills for Claude Code; mine it for extras |
| 🔍 [nexu-io/html-video](https://github.com/nexu-io/html-video) | 5k | Apache-2.0 | Alternative HTML-to-video engine if HyperFrames falls short |
| 🔍 [nicolaigaina/ai-video-captions](https://github.com/nicolaigaina/ai-video-captions) | 82 | MIT | Trending animated caption styles to borrow from |
| 🔍 [Dayamaya-K/flight-map-studio](https://github.com/Dayamaya-K/flight-map-studio) | 5 | MIT | Animated route maps in the browser; starting point for Vox map moves |
| 🔍 [Robj1925/free-sfx-library](https://github.com/Robj1925/free-sfx-library) | 8 | CC0 | 7,800+ sound effects marked CC0 / public domain. New and small, so spot-check sources |
| ⚠️ [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | 150k | MIT | Topic-to-short-video automation. Study its pipeline; its stock-footage output is too generic for our brand |
| ⚠️ [wesbos/dad-jokes](https://github.com/wesbos/dad-jokes) | 2.7k | none | Big dad-joke list. No licence, so use for inspiration and write our own |

### Meme sound effects
GitHub "meme sound" repos are almost all clips ripped from YouTube or films, with no licence. Don't use them. For the meme feel, get the sound type (vine boom, bruh, airhorn, record scratch, sad trombone, rimshot) from CC0 libraries, vidIQ SFX, or recreate it. TikTok's own in-app sounds are also fine when added inside TikTok.

### Dad jokes
No tool needed: the script stage writes one original dad joke tied to the topic, landed with a rimshot or "ba-dum-tss". The icanhazdadjoke API is fine for brainstorming.
