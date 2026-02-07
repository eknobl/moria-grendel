"""Video generation helper for Moria Grendel content.

Veo 3.1 and Kling do not have public APIs, so this script serves as a
workflow helper: it prints the correct video prompt for a given scene type
and tracks the output once the user provides the generated file path.
"""

import json
import sys
from datetime import datetime
from pathlib import Path

import click

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.config import ASSET_LOG_PATH, load_prompt


VIDEO_SCENES = [
    "static_camera",
    "working_desk",
    "cafe_scene",
    "walking_outdoor",
    "reading",
    "fashion",
    "direct_to_camera",
]


def _log_asset(file_path, scene, tool):
    """Log the video asset."""
    log_data = []
    if ASSET_LOG_PATH.exists():
        log_data = json.loads(ASSET_LOG_PATH.read_text())

    log_data.append(
        {
            "type": "video",
            "file": str(file_path),
            "scene": scene,
            "tool": tool,
            "timestamp": datetime.now().isoformat(),
        }
    )

    ASSET_LOG_PATH.write_text(json.dumps(log_data, indent=2))


@click.command()
@click.option(
    "--scene",
    type=click.Choice(VIDEO_SCENES),
    required=True,
    help="Video scene type",
)
@click.option(
    "--tool",
    type=click.Choice(["veo", "kling"]),
    default="veo",
    help="Video generation tool",
)
@click.option(
    "--image",
    "image_path",
    type=click.Path(exists=True),
    help="Source image to animate",
)
@click.option(
    "--register",
    "register_path",
    type=click.Path(exists=True),
    help="Register a manually generated video file",
)
def main(scene, tool, image_path, register_path):
    """Print video prompts and track generated videos.

    Examples:
        python scripts/generate_video.py --scene working_desk --tool veo
        python scripts/generate_video.py --scene cafe_scene --register /path/to/video.mp4
    """
    if register_path:
        _log_asset(register_path, scene, tool)
        click.echo(f"Registered: {register_path}")
        click.echo(f"  Scene: {scene}, Tool: {tool}")
        return

    prompt = load_prompt(f"video_prompts/{scene}.txt")

    click.echo(f"\n{'='*60}")
    click.echo(f"VIDEO PROMPT - {scene.upper()} ({tool.upper()})")
    click.echo(f"{'='*60}\n")

    if image_path:
        click.echo(f"Source image: {image_path}")
        click.echo("")

    click.echo(prompt)

    click.echo(f"\n{'='*60}")
    click.echo(f"INSTRUCTIONS:")
    click.echo(f"  1. Open {tool.title()} and upload your source image")
    click.echo(f"  2. Paste the prompt above")
    click.echo(f"  3. Set format: 9:16 vertical, 1080x1920")
    click.echo(f"  4. Generate and download the result")
    click.echo(f"  5. Register the output:")
    click.echo(
        f"     python scripts/generate_video.py --scene {scene} --register /path/to/video.mp4"
    )
    click.echo(f"{'='*60}")


if __name__ == "__main__":
    main()
