"""CLI tool for tracking Moria Grendel content assets."""

import json
import sys
from datetime import datetime
from pathlib import Path

import click

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.config import ASSET_LOG_PATH, DATA_DIR


def _load_log():
    """Load the asset log."""
    if ASSET_LOG_PATH.exists():
        return json.loads(ASSET_LOG_PATH.read_text())
    return []


def _save_log(data):
    """Save the asset log."""
    ASSET_LOG_PATH.write_text(json.dumps(data, indent=2))


@click.group()
def cli():
    """Track and query Moria Grendel content assets.

    Examples:
        python scripts/asset_tracker.py add --type image --file img.png --tool midjourney
        python scripts/asset_tracker.py list --week 1
        python scripts/asset_tracker.py report
    """
    pass


@cli.command()
@click.option(
    "--type",
    "asset_type",
    required=True,
    type=click.Choice(["image", "video", "audio", "script", "post"]),
    help="Type of asset",
)
@click.option("--file", "file_path", required=True, help="Path to the asset file")
@click.option(
    "--tool",
    required=True,
    help="Tool used (midjourney, freepik, elevenlabs, veo, kling, anthropic)",
)
@click.option("--prompt", "prompt_text", default="", help="Prompt used to generate")
@click.option("--day", type=int, help="Content calendar day number")
@click.option("--notes", default="", help="Additional notes")
def add(asset_type, file_path, tool, prompt_text, day, notes):
    """Add an asset to the tracking log."""
    log = _load_log()

    entry = {
        "type": asset_type,
        "file": file_path,
        "tool": tool,
        "prompt": prompt_text,
        "day": day,
        "notes": notes,
        "timestamp": datetime.now().isoformat(),
    }

    log.append(entry)
    _save_log(log)

    click.echo(f"Added {asset_type}: {file_path}")
    click.echo(f"  Tool: {tool}")
    if day:
        click.echo(f"  Day: {day}")
    click.echo(f"  Total assets tracked: {len(log)}")


@cli.command("list")
@click.option("--week", type=int, help="Filter by week (1-4)")
@click.option(
    "--type",
    "asset_type",
    type=click.Choice(["image", "video", "audio", "script", "post"]),
    help="Filter by type",
)
@click.option("--tool", help="Filter by tool")
def list_assets(week, asset_type, tool):
    """List tracked assets with optional filters."""
    log = _load_log()

    if not log:
        click.echo("No assets tracked yet.")
        return

    filtered = log

    if week:
        start_day = (week - 1) * 7 + 1
        end_day = start_day + 6
        filtered = [
            a
            for a in filtered
            if a.get("day") and start_day <= a["day"] <= end_day
        ]

    if asset_type:
        filtered = [a for a in filtered if a.get("type") == asset_type]

    if tool:
        filtered = [a for a in filtered if a.get("tool") == tool]

    if not filtered:
        click.echo("No matching assets found.")
        return

    click.echo(f"\nAssets ({len(filtered)} found):")
    click.echo("-" * 60)
    for i, asset in enumerate(filtered, 1):
        day_str = f"Day {asset['day']}" if asset.get("day") else "No day"
        click.echo(f"  {i}. [{asset['type'].upper()}] {asset['file']}")
        click.echo(f"     {day_str} | {asset['tool']} | {asset['timestamp'][:10]}")
        if asset.get("notes"):
            click.echo(f"     Note: {asset['notes']}")


@cli.command()
def report():
    """Generate a summary report of all tracked assets."""
    log = _load_log()

    if not log:
        click.echo("No assets tracked yet.")
        return

    # Count by type
    type_counts = {}
    tool_counts = {}
    for asset in log:
        t = asset.get("type", "unknown")
        type_counts[t] = type_counts.get(t, 0) + 1
        tool = asset.get("tool", "unknown")
        tool_counts[tool] = tool_counts.get(tool, 0) + 1

    click.echo("\n# Moria Grendel Asset Report")
    click.echo(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    click.echo(f"Total assets: {len(log)}")

    click.echo("\n## By Type")
    for t, count in sorted(type_counts.items()):
        click.echo(f"  {t}: {count}")

    click.echo("\n## By Tool")
    for t, count in sorted(tool_counts.items()):
        click.echo(f"  {t}: {count}")

    # By week
    click.echo("\n## By Week")
    for week in range(1, 5):
        start = (week - 1) * 7 + 1
        end = start + 6
        week_assets = [
            a for a in log if a.get("day") and start <= a["day"] <= end
        ]
        if week_assets:
            click.echo(f"  Week {week} (Days {start}-{end}): {len(week_assets)} assets")

    # Recent
    click.echo("\n## Recent (last 5)")
    for asset in log[-5:]:
        click.echo(f"  [{asset['type']}] {asset.get('file', 'N/A')} ({asset['timestamp'][:10]})")


@cli.command()
def clear():
    """Clear all tracked assets (with confirmation)."""
    log = _load_log()
    if not log:
        click.echo("No assets to clear.")
        return

    if click.confirm(f"Delete {len(log)} tracked assets?"):
        _save_log([])
        click.echo("Asset log cleared.")
    else:
        click.echo("Cancelled.")


if __name__ == "__main__":
    cli()
