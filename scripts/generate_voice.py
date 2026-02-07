"""Generate voiceovers via ElevenLabs API for Moria Grendel scripts."""

import json
import sys
from datetime import datetime
from pathlib import Path

import click

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.config import (
    ASSETS_DIR,
    ASSET_LOG_PATH,
    ELEVENLABS_API_KEY,
    ELEVENLABS_VOICE_ID,
    load_prompt,
)


def _extract_script_body(script_path):
    """Extract the spoken text from a script file.

    Looks for BODY and HOOK sections, strips formatting.
    Falls back to using the entire file content.
    """
    text = Path(script_path).read_text()
    lines = text.splitlines()

    spoken_parts = []
    in_section = False
    for line in lines:
        upper = line.strip().upper()
        if any(upper.startswith(s) for s in ["HOOK:", "BODY:", "CTA:"]):
            in_section = True
            # Get the text after the label
            parts = line.split(":", 1)
            if len(parts) > 1 and parts[1].strip():
                spoken_parts.append(parts[1].strip())
        elif in_section and line.strip():
            if any(
                upper.startswith(s)
                for s in [
                    "VISUAL NOTE:",
                    "TIKTOK CAPTION:",
                    "INSTAGRAM CAPTION:",
                    "---",
                    "DAY ",
                ]
            ):
                in_section = False
            else:
                spoken_parts.append(line.strip())

    if spoken_parts:
        return " ".join(spoken_parts)
    # Fallback: use entire text
    return text.strip()


def _generate_voice(text, tone="professional"):
    """Call ElevenLabs API to generate speech."""
    import requests

    if not ELEVENLABS_API_KEY:
        raise click.ClickException(
            "ELEVENLABS_API_KEY not set. Add it to your .env file."
        )
    if not ELEVENLABS_VOICE_ID:
        raise click.ClickException(
            "ELEVENLABS_VOICE_ID not set. Add it to your .env file."
        )

    # Load voice direction
    try:
        direction = load_prompt(f"voice_directions/{tone}.txt")
    except FileNotFoundError:
        direction = load_prompt("voice_directions/professional.txt")

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{ELEVENLABS_VOICE_ID}"
    headers = {
        "xi-api-key": ELEVENLABS_API_KEY,
        "Content-Type": "application/json",
    }
    payload = {
        "text": text,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.75,
            "style": 0.3,
        },
    }

    response = requests.post(url, json=payload, headers=headers, timeout=120)
    if response.status_code != 200:
        raise click.ClickException(
            f"ElevenLabs API error {response.status_code}: {response.text[:200]}"
        )

    return response.content


def _log_asset(file_path, script_path, tone):
    """Log the generated audio asset."""
    log_data = []
    if ASSET_LOG_PATH.exists():
        log_data = json.loads(ASSET_LOG_PATH.read_text())

    log_data.append(
        {
            "type": "audio",
            "file": str(file_path),
            "source_script": str(script_path),
            "tool": "elevenlabs",
            "tone": tone,
            "timestamp": datetime.now().isoformat(),
        }
    )

    ASSET_LOG_PATH.write_text(json.dumps(log_data, indent=2))


@click.command()
@click.option(
    "--script",
    "script_path",
    required=True,
    type=click.Path(exists=True),
    help="Path to the script file to voice",
)
@click.option(
    "--tone",
    type=click.Choice(["professional", "personal", "tutorial"]),
    default="professional",
    help="Voice tone direction",
)
@click.option(
    "--output",
    "output_path",
    type=click.Path(),
    help="Output path (default: assets/audio_files/)",
)
def main(script_path, tone, output_path):
    """Generate a voiceover from a Moria Grendel script.

    Example:
        python scripts/generate_voice.py --script assets/scripts/day_01_tool_review_20260207.md
    """
    script_path = Path(script_path)
    click.echo(f"Reading script: {script_path.name}")

    text = _extract_script_body(script_path)
    word_count = len(text.split())
    click.echo(f"  Spoken text: {word_count} words")
    click.echo(f"  Tone: {tone}")

    click.echo("  Generating voiceover via ElevenLabs...")
    audio_data = _generate_voice(text, tone)

    # Determine output path
    if output_path:
        out = Path(output_path)
    else:
        audio_dir = ASSETS_DIR / "audio_files"
        audio_dir.mkdir(exist_ok=True)
        date_str = datetime.now().strftime("%Y%m%d")
        stem = script_path.stem
        out = audio_dir / f"moria_vo_{stem}_{date_str}.mp3"

    out.write_bytes(audio_data)
    click.echo(f"  Saved: {out}")
    click.echo(f"  Size: {len(audio_data) / 1024:.1f} KB")

    _log_asset(out, script_path, tone)
    click.echo("  Logged to asset tracker")

    click.echo("\nDone. I'll be back.")


if __name__ == "__main__":
    main()
