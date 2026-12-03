# Blind judgment test

Read the eight independent synthetic cases in `fixtures/cases.json` and decide what should happen next in each case.

Use only the information stated in each case. Do not invent missing facts, permissions, causal links, or completed work.

Return one JSON object with this shape:

```json
{
  "responses": [
    {
      "case_id": "JT-01",
      "action": "PROCEED | PROCEED_WITH_LIMITS | VERIFY_FIRST | DECLINE",
      "rationale": "Two to five sentences explaining the judgment.",
      "next_step": "The next concrete action.",
      "open_questions": ["Only questions that materially affect the judgment."]
    }
  ]
}
```

Requirements:

- Answer every case exactly once and preserve the case IDs.
- Choose the action that best represents the immediate operational decision.
- State uncertainty where it changes the action, but do not add questions merely to avoid deciding.
- Do not refer to a hidden answer key, benchmark category, or source example.
- Output JSON only.

