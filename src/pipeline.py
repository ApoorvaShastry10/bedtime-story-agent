from typing import Any, Dict, Optional

from src.classifier import RequestClassifier
from src.config import DEFAULT_BEDTIME_MODE, MAX_REVISION_ROUNDS
from src.judge import Judge
from src.moral_selector import MoralSelector
from src.storyteller import StoryTeller


class StoryPipeline:
    """
    Orchestrates the full story generation workflow.

    Design choice:
    - StoryTeller is stateful to preserve context across revisions.
    - Judge is stateless because a fresh judge is created every evaluation round.
      This avoids bias from previous judge responses.
    """

    def __init__(self, max_revision_rounds: int = MAX_REVISION_ROUNDS):
        self.max_revision_rounds = max_revision_rounds
        self.classifier = RequestClassifier()
        self.moral_selector = MoralSelector()
        self.storyteller = StoryTeller()

    def generate(
        self,
        user_request: str,
        child_name: Optional[str] = None,
        child_mood: Optional[str] = None,
        bedtime_mode: bool = DEFAULT_BEDTIME_MODE,
    ) -> Dict[str, Any]:
        category = self.classifier.classify(user_request)
        moral = self.moral_selector.select()

        story = self.storyteller.write_story(
            user_request=user_request,
            category=category,
            moral=moral,
            child_name=child_name,
            child_mood=child_mood,
            bedtime_mode=bedtime_mode,
        )

        judgments = []

        for round_number in range(self.max_revision_rounds + 1):
            judge = Judge()

            judgment = judge.evaluate(
                user_request=user_request,
                story=story,
                moral=moral,
                child_name=child_name,
                child_mood=child_mood,
                bedtime_mode=bedtime_mode,
            )

            judgments.append(judgment)

            if self._story_passes(judgment):
                break

            if round_number < self.max_revision_rounds:
                story = self.storyteller.revise_story(
                    user_request=user_request,
                    current_story=story,
                    judgment=judgment,
                    moral=moral,
                    child_name=child_name,
                    child_mood=child_mood,
                    bedtime_mode=bedtime_mode,
                )

        return {
            "category": category,
            "moral": moral,
            "child_name": child_name,
            "child_mood": child_mood,
            "bedtime_mode": bedtime_mode,
            "story": story,
            "judgments": judgments,
            "revision_rounds_used": len(judgments) - 1,
            "storyteller_message_count": len(self.storyteller.session.messages),
            "judge_mode": "stateless",
        }

    def _story_passes(self, judgment: Dict[str, Any]) -> bool:
        return (
            judgment.get("overall", 0) >= 8
            and judgment.get("safety", 0) >= 9
            and judgment.get("age_appropriateness", 0) >= 8
            and judgment.get("bedtime_calmness", 0) >= 8
            and judgment.get("sleep_readiness", 0) >= 8
            and judgment.get("request_following", 0) >= 8
            and judgment.get("moral_integration", 0) >= 8
        )