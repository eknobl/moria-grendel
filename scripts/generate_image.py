"""Generate images for Moria Grendel content via Freepik API or manual Midjourney output."""

import json
import sys
from datetime import datetime
from pathlib import Path

import click

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.config import (
    ASSETS_DIR,
    ASSET_LOG_PATH,
    FREEPIK_API_KEY,
    IMAGE_SCENARIOS,
    load_prompt,
)


def _load_image_prompt(scenario, tool):
    """Load the appropriate image prompt template."""
    prefix = "midjourney" if tool == "midjourney" else "freepik"
    try:
        return load_prompt(f"image_prompts/{prefix}_{scenario}.txt")
    except FileNotFoundError:
        click.echo(f"  Warning: No {prefix}_{scenario}.txt, using base template")
        return load_prompt(f"image_prompts/{prefix}_base.txt")


def _generate_freepik(prompt, scenario):
    """Call Freepik API to generate an image."""
    import requests

    if not FREEPIK_API_KEY:
        raise click.ClickException(
            "FREEPIK_API_KEY not set. Add it to your .env file."
        )

    url = "https://api.freepik.com/v1/ai/text-to-image"
    headers = {
        "x-freepik-api-key": FREEPIK_API_KEY,
        "Content-Type": "application/json",
    }
    payload = {
        "prompt": prompt,
        "negative_prompt": "blurry, low quality, distorted face, extra fingers, bad anatomy",
        "image": {
            "size": {"width": 1080, "height": 1920},
        },
    }

    response = requests.post(url, json=payload, headers=headers, timeout=120)
    if response.status_code != 200:
        raise click.ClickException(
            f"Freepik API error {response.status_code}: {response.text[:200]}"
        )

    result = response.json()
    # Freepik returns base64 or URL depending on the endpoint
    if "data" in result and len(result["data"]) > 0:
        image_data = result["data"][0]
        if "base64" in image_data:
            import base64

            return base64.b64decode(image_data["base64"])
        elif "url" in image_data:
            img_response = requests.get(image_data["url"], timeout=60)
            return img_response.content

    raise click.ClickException("Unexpected Freepik API response format")


def _log_asset(file_path, scenario, tool, prompt):
    """Log the generated image asset."""
    log_data = []
    if ASSET_LOG_PATH.exists():
        log_data = json.loads(ASSET_LOG_PATH.read_text())

    log_data.append(
        {
            "type": "image",
            "file": str(file_path),
            "scenario": scenario,
            "tool": tool,
            "prompt": prompt[:200],
            "timestamp": datetime.now().isoformat(),
        }
    )

    ASSET_LOG_PATH.write_text(json.dumps(log_data, indent=2))


@click.command()
@click.option(
    "--scenario",
    type=click.Choice(IMAGE_SCENARIOS),
    required=True,
    help="Scene type for the image",
)
@click.option(
    "--tool",
    type=click.Choice(["freepik", "midjourney"]),
    default="freepik",
    help="Generation tool to use",
)
@click.option("--manual", is_flag=True, help="Print prompt for manual use (Midjourney)")
@click.option("--custom", type=str, help="Custom details to append to the prompt")
@click.option("--output", type=click.Path(), help="Custom output path")
def main(scenario, tool, manual, custom, output):
    """Generate a Moria Grendel image for a specific scenario.

    Examples:
        python scripts/generate_image.py --scenario office --tool freepik
        python scripts/generate_image.py --scenario cafe --tool midjourney --manual
        python scripts/generate_image.py --scenario urban --custom "holding coffee cup"
    """
    prompt = _load_image_prompt(scenario, tool)

    if custom:
        prompt = prompt.rstrip() + f", {custom}"

    if manual or tool == "midjourney":
        click.echo(f"\n{'='*60}")
        click.echo(f"MIDJOURNEY PROMPT - {scenario.upper()}")
        click.echo(f"{'='*60}\n")
        click.echo(prompt)
        click.echo(f"\n{'='*60}")
        click.echo("Copy the prompt above and paste into Midjourney.")
        click.echo("After generation, register the asset with:")
        click.echo(
            f'  python scripts/asset_tracker.py add --type image --tool midjourney --file /path/to/image.png --prompt "{prompt[:60]}..."'
        )
        return

    click.echo(f"Generating {scenario} image via Freepik...")
    click.echo(f"  Prompt: {prompt[:80]}...")

    image_data = _generate_freepik(prompt, scenario)

    # Save
    if output:
        out = Path(output)
    else:
        img_dir = ASSETS_DIR / "generated_images"
        img_dir.mkdir(exist_ok=True)
        date_str = datetime.now().strftime("%Y%m%d")
        out = img_dir / f"moria_{scenario}_{date_str}.png"

    out.write_bytes(image_data)
    click.echo(f"  Saved: {out}")
    click.echo(f"  Size: {len(image_data) / 1024:.1f} KB")

    _log_asset(out, scenario, tool, prompt)
    click.echo("  Logged to asset tracker")

    # Quick quality check
    try:
        from PIL import Image

        img = Image.open(out)
        w, h = img.size
        click.echo(f"  Resolution: {w}x{h}")
        if w < 1080 or h < 1920:
            click.echo("  Warning: Resolution below 1080x1920 target")
    except ImportError:
        pass

    click.echo("\nDone. I'll be back.")


if __name__ == "__main__":
    main()
