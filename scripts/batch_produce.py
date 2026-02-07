"""Batch production orchestrator for Moria Grendel weekly content.

Ties together script generation, image generation, and voice generation
into a single command for producing a week of content.
"""

import subprocess
import sys
from pathlib import Path

import click

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.config import ASSETS_DIR, IMAGE_SCENARIOS, CONTENT_TYPES


# Default content mix per week (maps day-in-week to content type)
WEEKLY_MIX = [
    "tool_review",       # Day 1
    "learning_journey",  # Day 2
    "industry_news",     # Day 3
    "meta",              # Day 4
    "personal",          # Day 5
    "personal",          # Day 6
    "learning_journey",  # Day 7
]

# Default scene for each content type
TYPE_TO_SCENE = {
    "tool_review": "office",
    "learning_journey": "office",
    "industry_news": "studio",
    "meta": "studio",
    "personal": "cafe",
    "writing": "reading",
    "commentary": "urban",
}


def _run_script(cmd):
    """Run a script command and return success status."""
    result = subprocess.run(
        cmd, shell=True, capture_output=True, text=True, timeout=120
    )
    if result.returncode != 0:
        click.echo(f"    Error: {result.stderr[:200]}")
        return False
    click.echo(result.stdout.rstrip())
    return True


@click.command()
@click.option("--week", type=int, required=True, help="Week number (1-4)")
@click.option(
    "--skip-scripts", is_flag=True, help="Skip script generation"
)
@click.option(
    "--skip-images", is_flag=True, help="Skip image generation"
)
@click.option(
    "--skip-voice", is_flag=True, help="Skip voice generation"
)
@click.option(
    "--image-tool",
    type=click.Choice(["freepik", "midjourney"]),
    default="freepik",
    help="Image generation tool",
)
def main(week, skip_scripts, skip_images, skip_voice, image_tool):
    """Run a full batch production session for one week of content.

    This orchestrates script generation, image generation, and voice generation
    for all days in the specified week.

    Example:
        python scripts/batch_produce.py --week 1
        python scripts/batch_produce.py --week 2 --skip-images
    """
    start_day = (week - 1) * 7 + 1
    end_day = min(start_day + 6, 30)
    days = list(range(start_day, end_day + 1))

    click.echo(f"\n{'='*60}")
    click.echo(f"BATCH PRODUCTION - WEEK {week} (Days {start_day}-{end_day})")
    click.echo(f"{'='*60}\n")

    scripts_dir = Path(__file__).parent
    generated_scripts = []

    # Step 1: Generate scripts
    if not skip_scripts:
        click.echo("STEP 1: Generating Scripts")
        click.echo("-" * 40)
        for i, day in enumerate(days):
            content_type = WEEKLY_MIX[i % len(WEEKLY_MIX)]
            click.echo(f"\n  Day {day} ({content_type}):")
            cmd = (
                f"{sys.executable} {scripts_dir}/generate_script.py "
                f"--day {day} --type {content_type}"
            )
            _run_script(cmd)

            # Find the generated script file
            script_files = sorted(
                (ASSETS_DIR / "scripts").glob(f"day_{day:02d}_*"),
                key=lambda p: p.stat().st_mtime,
                reverse=True,
            )
            if script_files:
                generated_scripts.append((day, content_type, script_files[0]))
    else:
        click.echo("STEP 1: Skipping script generation")

    # Step 2: Generate images
    if not skip_images:
        click.echo(f"\n\nSTEP 2: Generating Images ({image_tool})")
        click.echo("-" * 40)
        for i, day in enumerate(days):
            content_type = WEEKLY_MIX[i % len(WEEKLY_MIX)]
            scenario = TYPE_TO_SCENE.get(content_type, "office")
            click.echo(f"\n  Day {day} ({scenario}):")

            manual_flag = "--manual" if image_tool == "midjourney" else ""
            cmd = (
                f"{sys.executable} {scripts_dir}/generate_image.py "
                f"--scenario {scenario} --tool {image_tool} {manual_flag}"
            )
            _run_script(cmd)
    else:
        click.echo("\nSTEP 2: Skipping image generation")

    # Step 3: Generate voiceovers
    if not skip_voice and generated_scripts:
        click.echo("\n\nSTEP 3: Generating Voiceovers")
        click.echo("-" * 40)
        for day, content_type, script_path in generated_scripts:
            tone = "tutorial" if content_type == "tool_review" else "professional"
            click.echo(f"\n  Day {day} ({tone}):")
            cmd = (
                f"{sys.executable} {scripts_dir}/generate_voice.py "
                f"--script {script_path} --tone {tone}"
            )
            _run_script(cmd)
    elif skip_voice:
        click.echo("\nSTEP 3: Skipping voice generation")
    else:
        click.echo("\nSTEP 3: No scripts available for voice generation")

    # Step 4: Manual steps
    click.echo(f"\n\n{'='*60}")
    click.echo("MANUAL STEPS REMAINING")
    click.echo(f"{'='*60}")
    click.echo("""
  1. VIDEO GENERATION
     - Open Veo 3.1 or Kling
     - Use generated images as source frames
     - Apply video prompts from prompts/video_prompts/
     - Run: python scripts/generate_video.py --scene [type]

  2. EDITING
     - Import assets into CapCut
     - Sync voiceover to video
     - Add text overlays and music
     - Export at 1080x1920, 30fps minimum

  3. QUALITY CHECK
     - Run: python scripts/quality_check.py [file]
     - Complete manual checklist for each post

  4. POSTING
     - Upload to TikTok at optimal times (7-9 AM, 12-1 PM, 7-9 PM)
     - Cross-post to Instagram Reels
     - Use generated captions from script files
""")

    # Summary
    click.echo(f"{'='*60}")
    click.echo("BATCH SUMMARY")
    click.echo(f"{'='*60}")
    click.echo(f"  Week: {week}")
    click.echo(f"  Days: {start_day}-{end_day}")
    click.echo(f"  Scripts generated: {len(generated_scripts)}")
    click.echo(f"  Image tool: {image_tool}")
    click.echo(f"\nI'll be back. - Moria")


if __name__ == "__main__":
    main()
