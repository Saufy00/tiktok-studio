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
