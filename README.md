# Bedtime Story Agent

This project is a submission for the Hippocratic AI coding assignment.

It generates bedtime stories for children ages 5 to 10 using a small multi-agent LLM pipeline.

## Standout Features

### 1. Bedtime Mode

The system does not just generate a story. It optimizes the story for bedtime.

When bedtime mode is enabled, the storyteller is instructed to:
- start with gentle curiosity,
- keep conflict small and safe,
- gradually slow the pacing,
- use softer imagery near the end,
- finish with a peaceful, sleep-ready ending.

The judge also scores `sleep_readiness`.

### 2. Light Personalization

The user can optionally provide:
- child name,
- child mood.

Examples:
- child name: `Maya`
- child mood: `nervous about school`

The story adapts gently to the child without becoming too heavy or clinical.

### 3. Moral Selector

A `MoralSelector` randomly chooses a gentle child-friendly moral, such as:

> Small acts of kindness can make a big difference.

The storyteller must weave the moral naturally into the story. The judge evaluates `moral_integration` to make sure it does not feel preachy.

### 4. Stateful Storyteller, Stateless Judge

The `StoryTeller` keeps its chat history across revisions. This helps maintain story coherence.

The `Judge` is recreated every evaluation round. This makes evaluation stateless and reduces bias from previous judge responses.

## Architecture

1. `RequestClassifier`
   - Classifies the story request into a category.

2. `MoralSelector`
   - Randomly selects a gentle moral.

3. `StoryTeller`
   - Owns a stateful chat session.
   - Writes the first draft.
   - Revises based on judge feedback.

4. `Judge`
   - Evaluates the story as JSON.
   - A fresh judge is created each round.

5. `StoryPipeline`
   - Orchestrates classification, moral selection, generation, judging, and revision.

## Block Diagram

```text
+----------------+
|      User      |
| story request  |
+-------+--------+
        |
        v
+----------------------+
| Personalization      |
| child name + mood    |
+----------+-----------+
           |
           v
+----------------------+
| RequestClassifier    |
| detects story type   |
+----------+-----------+
           |
           v
+----------------------+
| MoralSelector        |
| chooses gentle moral |
+----------+-----------+
           |
           v
+-----------------------------+
| StoryTeller Agent           |
| stateful chat history       |
| bedtime-mode story draft    |
+-------------+---------------+
              |
              v
+-----------------------------+
| Stateless Judge Agent       |
| fresh judge each round      |
| scores story as JSON        |
+-------------+---------------+
              |
              v
+-----------------------------+
| Revision Controller         |
| pass/fail quality threshold |
+-------------+---------------+
              |
       if story fails
              +------------------> StoryTeller revises with judge feedback
              |
       if story passes
              v
+-----------------------------+
| Final Story + Moral + Scores|
+-----------------------------+