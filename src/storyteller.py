import json
from typing import Any, Dict, Optional

from src.chat_session import ChatSession
from src.prompts import STORYTELLER_SYSTEM_PROMPT


class StoryTeller:
    def __init__(self):
        self.session = ChatSession(
            system_prompt=STORYTELLER_SYSTEM_PROMPT,
            name="StoryTeller",
        )

    def write_story(
        self,
        user_request: str,
        category: str,
        moral: str,
        child_name: Optional[str],
        child_mood: Optional[str],
        bedtime_mode: bool,
    ) -> str:
        prompt = self._build_story_prompt(
            user_request=user_request,
            category=category,
            moral=moral,
            child_name=child_name,
            child_mood=child_mood,
            bedtime_mode=bedtime_mode,
        )

        return self.session.ask(
            user_message=prompt,
            max_tokens=3000,
            temperature=0.8,
        )

    def revise_story(
        self,
        user_request: str,
        current_story: str,
        judgment: Dict[str, Any],
        moral: str,
        child_name: Optional[str],
        child_mood: Optional[str],
        bedtime_mode: bool,
    ) -> str:
        prompt = f"""
Revise the bedtime story using the judge's feedback.

ORIGINAL USER REQUEST:
{user_request}

CHILD NAME:
{child_name or "Not provided"}

CHILD MOOD:
{child_mood or "Not provided"}

BEDTIME MODE:
{bedtime_mode}

EXPECTED MORAL:
{moral}

CURRENT STORY:
{current_story}

JUDGE FEEDBACK:
{json.dumps(judgment, indent=2)}

Revision requirements:
- Keep the same core premise unless it is unsafe.
- Improve the specific problems found by the judge.
- Keep the story appropriate for ages 5 to 10.
- If a child name was provided, use it naturally.
- If a child mood was provided, gently support that mood.
- Preserve bedtime mode by gradually slowing the ending.
- Weave the moral naturally into the plot.
- Do not make the moral feel preachy.
- End with exactly this line:
Moral of the story: {moral}

Return only the revised story.
"""

        return self.session.ask(
            user_message=prompt,
            max_tokens=3000,
            temperature=0.6,
        )

    def _build_story_prompt(
        self,
        user_request: str,
        category: str,
        moral: str,
        child_name: Optional[str],
        child_mood: Optional[str],
        bedtime_mode: bool,
    ) -> str:
        return f"""
Write a bedtime story based on this request.

USER REQUEST:
{user_request}

CATEGORY:
{category}

CHILD NAME:
{child_name or "Not provided"}

CHILD MOOD:
{child_mood or "Not provided"}

BEDTIME MODE:
{bedtime_mode}

EXPECTED MORAL:
{moral}

Core requirements:
- Audience: children ages 5 to 10.
- Length: 700 to 1000 words.
- Include a short title.
- Use a clear beginning, middle, and end.
- Include a main character, a small problem, an attempt that does not fully work, a kind insight, and a satisfying resolution.
- Keep the tone warm, safe, gentle, imaginative, and bedtime-friendly.
- If a child name is provided, use it naturally as the main character or an important character.
- If a child mood is provided, gently adapt the emotional tone to support that mood.
- Gently weave the expected moral into the plot through character choices.
- Do not make the moral preachy.

Bedtime mode requirements:
- Begin with gentle curiosity.
- Keep the conflict small and safe.
- Reduce excitement as the story progresses.
- Near the end, use slower pacing, softer images, and calming language.
- End quietly and peacefully, suitable for sleep.

Category strategy:
- animal_friendship: emphasize loyalty, humor, and kindness.
- adventure: emphasize safe discovery, teamwork, and problem-solving.
- magical: emphasize wonder, simple magical rules, and emotional growth.
- everyday_problem: emphasize relatable feelings and gentle learning.
- comfort_or_fear: emphasize reassurance, courage, and safety.
- general: use a classic cozy bedtime story arc.

Safety rules:
- No intense danger.
- No graphic violence.
- No adult themes.
- No scary cliffhangers.
- No shame-based lessons.
- No medical, legal, or psychological advice.

At the very end, include exactly this line:
Moral of the story: {moral}

Return only the story.
"""