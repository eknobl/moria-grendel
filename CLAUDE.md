# CLAUDE.md

## Project: Moria Grendel AI Influencer Pipeline

### What This Is
Automation pipeline and character documentation for Moria Grendel, an openly AI-generated social media character for theaivideocreator.ai.

### Key Files
- `docs/CHARACTER_BIBLE.md` - Source of truth for personality, voice, and visual specs. Reference before generating any content.
- `docs/AUTOMATION_ROADMAP.md` - Phased automation plan.
- `prompts/system_prompt.txt` - Moria's voice/personality for LLM API calls.
- `scripts/config.py` - Centralized configuration (loads .env, defines paths and constants).

### Code Style
- Python: snake_case, PEP 8
- Keep scripts single-purpose (one script = one job)
- Use `click` for CLI interfaces
- API keys from `.env` via `python-dotenv` -- never hardcode
- Prefer clarity over cleverness

### Content Generation Rules
- Always reference the Character Bible for Moria's voice and personality
- All content must be transparent about being AI-generated
- Scripts output both TikTok and Instagram caption variants
- Image prompts must include: platinum blonde bob, light blue eyes, freckles, correct outfit

### Common Commands
```bash
python scripts/generate_script.py --week 1          # Generate all scripts for a week
python scripts/generate_script.py --day 3 --type personal  # Single script
python scripts/generate_voice.py --script path.md   # Generate voiceover
python scripts/generate_image.py --scenario office   # Generate image
python scripts/batch_produce.py --week 1             # Full batch session
python scripts/asset_tracker.py report               # Asset summary
```
