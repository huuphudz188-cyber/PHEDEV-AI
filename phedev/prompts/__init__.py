"""Smart Prompt Engineering & Self-Improvement package for PHEDEV AI VIP 3.0."""
from phedev.prompts.optimizer import (
    PromptEvolver,
    analyze_prompt,
    detect_language,
    optimize_prompt,
)
from phedev.prompts.templates import BLUEPRINTS, list_blueprints, recommend_blueprint

__all__ = [
    "BLUEPRINTS",
    "PromptEvolver",
    "analyze_prompt",
    "detect_language",
    "list_blueprints",
    "optimize_prompt",
    "recommend_blueprint",
]
