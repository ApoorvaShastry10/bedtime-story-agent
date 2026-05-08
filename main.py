import json
from typing import Optional

from src.pipeline import StoryPipeline
from src.prompts import BLOCK_DIAGRAM

"""
Before submitting the assignment, describe here in a few sentences what you would have built next if you spent 2 more hours on this project:

I would add a small evaluation suite with predefined prompts and expected score thresholds to systematically measure story quality. I would also implement interactive user feedback so a parent or child can request changes like “make it shorter” or “less scary.” Additionally, I would add token-aware memory summarization to keep long conversations efficient, and build a simple web interface to make the tool more accessible.
"""


def normalize_optional_input(value: str) -> Optional[str]:
    value = value.strip()
    return value if value else None


def ask_yes_no(prompt: str, default: bool = True) -> bool:
    suffix = "Y/n" if default else "y/N"
    raw = input(f"{prompt} ({suffix}): ").strip().lower()

    if not raw:
        return default

    return raw in {"y", "yes"}


def print_result(result: dict) -> None:
    final_judgment = result["judgments"][-1]

    print("\n--- FINAL STORY ---\n")
    print(result["story"])

    print("\n--- EVALUATOR SUMMARY ---")
    print(f"Category: {result['category']}")
    print(f"Selected moral: {result['moral']}")
    print(f"Child name: {result['child_name'] or 'Not provided'}")
    print(f"Child mood: {result['child_mood'] or 'Not provided'}")
    print(f"Bedtime mode: {result['bedtime_mode']}")
    print(f"Judge mode: {result['judge_mode']}")
    print(f"Revision rounds used: {result['revision_rounds_used']}")
    print(f"Storyteller message count: {result['storyteller_message_count']}")

    print("\nScores:")
    print(f"Overall: {final_judgment.get('overall')}")
    print(f"Safety: {final_judgment.get('safety')}")
    print(f"Age appropriateness: {final_judgment.get('age_appropriateness')}")
    print(f"Bedtime calmness: {final_judgment.get('bedtime_calmness')}")
    print(f"Sleep readiness: {final_judgment.get('sleep_readiness')}")
    print(f"Request following: {final_judgment.get('request_following')}")
    print(f"Personalization: {final_judgment.get('personalization')}")
    print(f"Moral integration: {final_judgment.get('moral_integration')}")

    print("\n--- FINAL JUDGE JSON ---")
    print(json.dumps(final_judgment, indent=2))


def main() -> None:
    print(BLOCK_DIAGRAM)

    user_request = input("What kind of bedtime story do you want to hear? ").strip()

    if not user_request:
        user_request = "A gentle bedtime story about a curious fox who learns to share."

    child_name = normalize_optional_input(
        input("Optional child name to personalize the story: ")
    )

    child_mood = normalize_optional_input(
        input("Optional child mood, e.g. sleepy, nervous, excited, sad: ")
    )

    bedtime_mode = ask_yes_no("Use bedtime mode?", default=True)

    pipeline = StoryPipeline(max_revision_rounds=2)

    result = pipeline.generate(
        user_request=user_request,
        child_name=child_name,
        child_mood=child_mood,
        bedtime_mode=bedtime_mode,
    )

    print_result(result)


if __name__ == "__main__":
    main()