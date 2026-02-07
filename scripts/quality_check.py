"""Quality check tool for Moria Grendel content assets."""

import sys
from pathlib import Path

import click

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.config import DOCS_DIR


IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
VIDEO_EXTENSIONS = {".mp4", ".mov", ".avi", ".webm"}
AUDIO_EXTENSIONS = {".mp3", ".wav", ".m4a"}


def _check_image(path):
    """Run automated checks on an image file."""
    results = []
    file_size = path.stat().st_size

    results.append(("File exists", True, ""))
    results.append(
        (
            "File size",
            file_size > 10_000,
            f"{file_size / 1024:.1f} KB" if file_size > 0 else "EMPTY",
        )
    )

    try:
        from PIL import Image

        img = Image.open(path)
        w, h = img.size
        results.append(("Resolution", w >= 1080 and h >= 1920, f"{w}x{h}"))
        results.append(("Aspect ratio", abs(h / w - 16 / 9) < 0.1, f"{h/w:.2f} (target: 1.78)"))
        results.append(("Format", img.format in ("PNG", "JPEG", "WEBP"), img.format or "unknown"))
    except ImportError:
        results.append(("Resolution check", False, "Pillow not installed"))

    return results


def _check_video(path):
    """Run basic checks on a video file."""
    results = []
    file_size = path.stat().st_size

    results.append(("File exists", True, ""))
    results.append(
        (
            "File size",
            file_size > 100_000,
            f"{file_size / (1024*1024):.1f} MB",
        )
    )
    results.append(("Format", path.suffix.lower() in VIDEO_EXTENSIONS, path.suffix))

    return results


def _check_audio(path):
    """Run basic checks on an audio file."""
    results = []
    file_size = path.stat().st_size

    results.append(("File exists", True, ""))
    results.append(
        (
            "File size",
            file_size > 5_000,
            f"{file_size / 1024:.1f} KB",
        )
    )
    results.append(("Format", path.suffix.lower() in AUDIO_EXTENSIONS, path.suffix))

    return results


def _print_manual_checklist(asset_type):
    """Print manual quality checks from the character bible."""
    click.echo(f"\n{'='*50}")
    click.echo("MANUAL QUALITY CHECKS")
    click.echo(f"{'='*50}")

    if asset_type == "image":
        checks = [
            "Face matches reference (eyes, freckles, face shape)",
            "Hair: platinum blonde, shoulder-length bob",
            "Outfit matches style guide for content type",
            "Hands look natural (if visible)",
            "Lighting quality is good",
            "No obvious AI artifacts",
            "Expression fits the intended mood",
            "Freckles visible on nose/cheeks",
        ]
    elif asset_type == "video":
        checks = [
            "No warping or morphing",
            "Smooth motion throughout",
            "Face consistency frame-to-frame",
            "Natural movement speed",
            "Lighting consistent throughout",
            "Background appropriate for content",
            "Duration: 5-60 seconds",
        ]
    elif asset_type == "audio":
        checks = [
            "Voice sounds natural (not robotic)",
            "Pacing is conversational",
            "Pronunciation correct",
            "No background noise or artifacts",
            "Audio levels normalized",
        ]
    else:
        checks = ["Review all quality criteria in docs/QUICK_CHECKLIST.md"]

    for i, check in enumerate(checks, 1):
        click.echo(f"  [ ] {i}. {check}")

    click.echo(f"\n{'='*50}")
    click.echo("THE 3-SECOND RULE:")
    click.echo("  1. Would I stop scrolling for this?")
    click.echo("  2. Is this obviously Moria?")
    click.echo("  3. Does this add value?")
    click.echo(f"{'='*50}")


@click.command()
@click.argument("file_path", type=click.Path(exists=True))
@click.option(
    "--type",
    "force_type",
    type=click.Choice(["image", "video", "audio"]),
    help="Override auto-detected type",
)
def main(file_path, force_type):
    """Run quality checks on a Moria Grendel content asset.

    Examples:
        python scripts/quality_check.py assets/generated_images/moria_office_20260207.png
        python scripts/quality_check.py output.mp4 --type video
    """
    path = Path(file_path)
    ext = path.suffix.lower()

    # Detect type
    if force_type:
        asset_type = force_type
    elif ext in IMAGE_EXTENSIONS:
        asset_type = "image"
    elif ext in VIDEO_EXTENSIONS:
        asset_type = "video"
    elif ext in AUDIO_EXTENSIONS:
        asset_type = "audio"
    else:
        raise click.ClickException(f"Unknown file type: {ext}. Use --type to specify.")

    click.echo(f"\nQuality Check: {path.name}")
    click.echo(f"Type: {asset_type}")
    click.echo("-" * 50)

    # Run automated checks
    if asset_type == "image":
        results = _check_image(path)
    elif asset_type == "video":
        results = _check_video(path)
    else:
        results = _check_audio(path)

    passed = 0
    failed = 0
    for name, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        else:
            failed += 1
        detail_str = f" ({detail})" if detail else ""
        click.echo(f"  [{status}] {name}{detail_str}")

    click.echo(f"\nAutomated: {passed} passed, {failed} failed")

    if failed > 0:
        click.echo("  Action: Fix failed checks before proceeding")

    # Print manual checklist
    _print_manual_checklist(asset_type)


if __name__ == "__main__":
    main()
