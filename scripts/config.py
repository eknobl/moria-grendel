"""Centralized configuration for Moria Grendel content pipeline."""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load .env from project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

# API Keys
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY", "")
ELEVENLABS_VOICE_ID = os.getenv("ELEVENLABS_VOICE_ID", "")
FREEPIK_API_KEY = os.getenv("FREEPIK_API_KEY", "")

# Directories
PROMPTS_DIR = PROJECT_ROOT / "prompts"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
DOCS_DIR = PROJECT_ROOT / "docs"
ASSETS_DIR = Path(os.getenv("ASSETS_DIR", PROJECT_ROOT / "assets"))
DATA_DIR = Path(os.getenv("DATA_DIR", PROJECT_ROOT / "data"))

# Ensure local dirs exist
ASSETS_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR.mkdir(parents=True, exist_ok=True)
for subdir in ["master_references", "generated_images", "video_outputs",
               "audio_files", "final_posts", "b_roll"]:
    (ASSETS_DIR / subdir).mkdir(exist_ok=True)

# Asset log
ASSET_LOG_PATH = DATA_DIR / "asset_log.json"

# Character constants
CHARACTER = {
    "name": "Moria Grendel",
    "age": "23-24",
    "role": "AI Video & Art Intern at The AI Video Creator",
    "nationality": "Mexican-Austrian",
    "pen_name": "Neuronomicon",
    "languages": ["English", "Spanish", "German (Viennese)"],
    "sign_off": "I'll be back",
    "mantra": "Honest. Curious. Transparently AI.",
}

# Platform settings
PLATFORMS = {
    "tiktok": {
        "resolution": "1080x1920",
        "aspect_ratio": "9:16",
        "max_duration": 60,
        "hashtag_count": (8, 12),
    },
    "instagram": {
        "resolution": "1080x1920",
        "aspect_ratio": "9:16",
        "max_duration": 90,
        "hashtag_count": (20, 25),
    },
}

# Hashtag sets
HASHTAGS = {
    "core": [
        "#AIVideo", "#AITools", "#ContentCreation",
        "#AIWorkflow", "#TechReview",
    ],
    "tool_review": [
        "#VideoEditing", "#AIContentCreation",
        "#CreatorEconomy", "#DigitalCreator",
    ],
    "workflow": [
        "#Productivity", "#CreatorTips",
        "#WorkflowOptimization", "#TechTips", "#ContentStrategy",
    ],
    "personal": [
        "#BookRecommendations", "#SciFiBooks",
        "#TacoTuesday", "#FashionTech", "#DigitalNomad",
    ],
    "meta": [
        "#AIInfluencer", "#AICharacter",
        "#AIExperiment", "#VirtualInfluencer", "#AICreator",
    ],
    "instagram_extra": [
        "#ReelsCreator", "#AIArt", "#TechContent",
        "#TransparentAI", "#ContentCreator", "#InstaReels",
    ],
}

# Content types and their associated templates
CONTENT_TYPES = {
    "tool_review": "Tool Review",
    "learning_journey": "Learning Journey",
    "personal": "Personal",
    "meta": "Meta / Behind-the-Scenes",
    "industry_news": "Industry News",
    "writing": "Writing & Creative Work",
    "commentary": "AI/Robot Commentary",
}

# Image scenarios
IMAGE_SCENARIOS = [
    "office", "cafe", "urban", "studio",
    "reading", "fashion", "casual", "taco",
]

# Anthropic model
ANTHROPIC_MODEL = "claude-sonnet-4-5-20250929"


def load_prompt(relative_path):
    """Load a prompt template from the prompts directory."""
    path = PROMPTS_DIR / relative_path
    if not path.exists():
        raise FileNotFoundError(f"Prompt template not found: {path}")
    return path.read_text().strip()


def get_system_prompt():
    """Load Moria's system prompt for LLM calls."""
    return load_prompt("system_prompt.txt")
