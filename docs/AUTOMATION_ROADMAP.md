# Automation Roadmap

The goal of this roadmap is to automate as much of the Moria Grendel content pipeline as possible, starting with what's scriptable today and building toward full automation. Moria Grendel is an openly AI-generated social media character for theaivideocreator.ai. The project uses Python scripts to automate content generation: scripts, images, voiceovers, and eventually video and posting. Available APIs include Anthropic (Claude), ElevenLabs, and Freepik (Seedream/Nano Banana Pro). Midjourney has no public API. Veo 3.1 and Kling have no public API. TikTok and Instagram posting APIs require business accounts.

## Current Architecture

```
Content Calendar -> Script Generation -> Image Generation -> Voice Generation -> Video Generation -> Edit & Post
                    (automated)          (partially auto)    (automated)         (manual)           (manual)
```

## Phase 1: Script & Voice Automation (Now)

**Goal:** Automate the writing and voice generation portions of the pipeline.

### Scripts Available

- `scripts/config.py` - Centralized configuration (API keys, paths, character constants)
- `scripts/generate_script.py` - Generate TikTok/Instagram scripts via Anthropic API
  - Single script: `python scripts/generate_script.py --day 1 --type tool_review`
  - Batch mode: `python scripts/generate_script.py --week 1`
  - Outputs: formatted script (hook/body/CTA), visual notes, TikTok caption, Instagram caption
- `scripts/generate_voice.py` - Generate voiceovers via ElevenLabs API
  - Usage: `python scripts/generate_voice.py --script path/to/script.md`
  - Saves audio to assets/audio_files/
- `scripts/asset_tracker.py` - Track all generated assets in JSON
  - Add: `python scripts/asset_tracker.py add --type image --file path --tool midjourney`
  - List: `python scripts/asset_tracker.py list --week 1`
  - Report: `python scripts/asset_tracker.py report`

### What This Automates

- Writing 7 scripts in Moria's voice (was 1 hour, now ~2 minutes)
- Generating all voiceovers for a week (was 30 minutes, now ~5 minutes)
- Asset tracking and reporting (was manual spreadsheet, now CLI)

## Phase 2: Image Generation (Weeks 2-3)

**Goal:** Automate image generation for scenarios where Freepik API is sufficient.

### Scripts

- `scripts/generate_image.py` - Generate images via Freepik API or output prompts for manual Midjourney use
  - Freepik: `python scripts/generate_image.py --scenario office --tool freepik`
  - Midjourney (manual): `python scripts/generate_image.py --scenario cafe --tool midjourney --manual`
  - Scenarios: office, cafe, urban, studio, reading, fashion, casual, taco

### Limitations

- Midjourney has no public API - requires manual copy-paste workflow
- Freepik image quality may not match Midjourney for character consistency
- Master reference images still need manual curation

### Milestone

Generate all images for a week with one command (Freepik) or with printed prompts for Midjourney.

## Phase 3: Pipeline Orchestration (Weeks 3-4)

**Goal:** Connect all automated steps into one end-to-end batch command.

### Scripts

- `scripts/batch_produce.py` - Orchestrate a full week of content
  - Usage: `python scripts/batch_produce.py --week 1`
  - Steps: read calendar -> generate scripts -> generate images -> generate voices -> print video instructions -> quality check -> summary report
- `scripts/quality_check.py` - Automated + manual quality verification
  - For images: checks resolution (>= 1080x1920), format, file existence
  - Prints manual checklist items for human review

### What Changes

- One command produces all automatable assets for a week
- Manual steps (video generation, final editing, posting) are clearly listed
- Quality gates prevent bad content from shipping

## Phase 4: Platform Integration (Month 2+)

**Goal:** Automate posting and performance tracking.

### Planned

- **TikTok API** - Direct posting (requires business account + API approval)
- **Instagram Graph API** - Reels posting (requires Facebook Business account)
- **Performance scraping** - Pull engagement metrics into data/performance_log.json
- **Automated reporting** - Weekly performance summaries generated from data
- **Content calendar optimization** - Use performance data to suggest next week's content mix

### Stretch Goals

- A/B testing framework for hooks (generate 2 variants, post the winner)
- Automated video generation when public APIs become available
- Real-time trend detection and content suggestions
- Community engagement automation (reply suggestions in Moria's voice)

## Automation Status Matrix

| Step | Tool | Status | Script |
|------|------|--------|--------|
| Script writing | Anthropic API | Automated | `generate_script.py` |
| Voice generation | ElevenLabs API | Automated | `generate_voice.py` |
| Image generation (Freepik) | Freepik API | Automated | `generate_image.py` |
| Image generation (Midjourney) | Midjourney | Manual (prompt output) | `generate_image.py --manual` |
| Video generation | Veo 3.1 / Kling | Manual | `generate_video.py` (helper) |
| Video editing | CapCut | Manual | - |
| Quality check | Pillow + manual | Semi-automated | `quality_check.py` |
| Asset tracking | JSON | Automated | `asset_tracker.py` |
| Batch orchestration | Python | Automated | `batch_produce.py` |
| TikTok posting | TikTok API | Planned (Phase 4) | - |
| Instagram posting | Instagram API | Planned (Phase 4) | - |
| Performance tracking | - | Planned (Phase 4) | - |

## Time Savings Estimate

| Task | Manual Time | Automated Time | Savings |
|------|-------------|----------------|---------|
| Write 7 scripts | 60 min | 2 min | 97% |
| Generate 7 voiceovers | 30 min | 5 min | 83% |
| Generate 7 images (Freepik) | 45 min | 3 min | 93% |
| Asset tracking | 20 min/week | 1 min | 95% |
| **Total per batch** | **~2.5 hours** | **~11 min** | **93%** |

Remaining manual work per batch: video generation (~45 min), editing (~1.5 hours), posting (~30 min).
