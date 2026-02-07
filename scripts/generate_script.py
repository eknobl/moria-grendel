"""Generate TikTok/Instagram scripts in Moria Grendel's voice via Anthropic API."""

import json
import sys
from datetime import datetime
from pathlib import Path

import click

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.config import (
    ANTHROPIC_API_KEY,
    ANTHROPIC_MODEL,
    ASSETS_DIR,
    CONTENT_TYPES,
    DOCS_DIR,
    get_system_prompt,
    load_prompt,
)


def _load_content_calendar():
    """Parse the content calendar markdown into a list of day entries."""
    cal_path = DOCS_DIR / "CONTENT_CALENDAR.md"
    if not cal_path.exists():
        return {}
    text = cal_path.read_text()
    entries = {}
    current_day = None
    current_lines = []
    for line in text.splitlines():
        if line.startswith("### Day ") or line.startswith("### DAY "):
            if current_day is not None:
                entries[current_day] = "\n".join(current_lines).strip()
            try:
                day_num = int(line.split()[2].strip(":").strip("."))
                current_day = day_num
                current_lines = [line]
            except (IndexError, ValueError):
                current_day = None
                current_lines = []
        elif current_day is not None:
            current_lines.append(line)
    if current_day is not None:
        entries[current_day] = "\n".join(current_lines).strip()
    return entries


def _generate_single_script(day_num, content_type, topic, calendar_context):
    """Call Anthropic API to generate one script."""
    import anthropic

    if not ANTHROPIC_API_KEY:
        raise click.ClickException(
            "ANTHROPIC_API_KEY not set. Add it to your .env file."
        )

    system_prompt = get_system_prompt()

    # Load the content type template
    template_file = f"script_templates/{content_type}.txt"
    try:
        template = load_prompt(template_file)
    except FileNotFoundError:
        template = load_prompt("script_templates/tool_review.txt")
        click.echo(f"  Warning: No template for '{content_type}', using tool_review")

    # Build the user prompt
    topic_text = topic or f"Day {day_num} content"
    if calendar_context:
        topic_text += f"\n\nContent calendar context:\n{calendar_context}"

    user_prompt = template.replace("{topic}", topic_text)

    client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
    response = client.messages.create(
        model=ANTHROPIC_MODEL,
        max_tokens=1500,
        system=system_prompt,
        messages=[{"role": "user", "content": user_prompt}],
    )

    return response.content[0].text


def _save_script(day_num, content_type, script_text):
    """Save generated script to output directory."""
    output_dir = ASSETS_DIR / "scripts"
    output_dir.mkdir(exist_ok=True)
    date_str = datetime.now().strftime("%Y%m%d")
    filename = f"day_{day_num:02d}_{content_type}_{date_str}.md"
    path = output_dir / filename
    path.write_text(script_text)
    return path


@click.command()
@click.option("--day", type=int, help="Day number from the content calendar (1-30)")
@click.option("--week", type=int, help="Generate all scripts for a week (1-4)")
@click.option(
    "--type",
    "content_type",
    type=click.Choice(list(CONTENT_TYPES.keys())),
    default="tool_review",
    help="Content type for the script",
)
@click.option("--topic", type=str, help="Override topic (instead of calendar)")
@click.option("--save/--no-save", default=True, help="Save to file (default: yes)")
def main(day, week, content_type, topic, save):
    """Generate TikTok/Instagram scripts in Moria's voice.

    Examples:
        python scripts/generate_script.py --day 1 --type tool_review
        python scripts/generate_script.py --week 1
        python scripts/generate_script.py --topic "Testing Runway ML Gen-4" --type tool_review
    """
    if not day and not week and not topic:
        raise click.ClickException("Provide --day, --week, or --topic")

    calendar = _load_content_calendar()

    if week:
        start_day = (week - 1) * 7 + 1
        end_day = min(start_day + 6, 30)
        days = list(range(start_day, end_day + 1))
        click.echo(f"Generating scripts for Week {week} (Days {start_day}-{end_day})")
    elif day:
        days = [day]
    else:
        # Topic-only mode, no specific day
        click.echo(f"Generating script for topic: {topic}")
        script = _generate_single_script(0, content_type, topic, "")
        click.echo("\n" + script)
        if save:
            path = _save_script(0, content_type, script)
            click.echo(f"\nSaved to: {path}")
        return

    for d in days:
        cal_context = calendar.get(d, "")
        click.echo(f"\nDay {d}: generating {content_type} script...")
        try:
            script = _generate_single_script(d, content_type, topic, cal_context)
            click.echo(script)
            if save:
                path = _save_script(d, content_type, script)
                click.echo(f"  Saved to: {path}")
        except Exception as e:
            click.echo(f"  Error: {e}", err=True)

    click.echo("\nDone. I'll be back.")


if __name__ == "__main__":
    main()
