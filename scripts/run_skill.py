#!/usr/bin/env python3
"""Python runner and input validator for uxd-ux-microcopy-error-messages."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "283",
  "slug": "uxd-ux-microcopy-error-messages",
  "title": "Writing Clear, Actionable UI Microcopy, Labels, and Error Messages",
  "description": "Crafts concise, human-centered interface copy for buttons, form labels, tooltips, confirmations, and error messages that reduce hesitation and prevent user mistakes.",
  "category": "UI/UX & Design Systems",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "UI Context & Trigger",
      "detail": "Where the copy appears (button, modal, inline validation, toast, tooltip) and what triggered it."
    },
    {
      "field": "Brand Voice Attributes",
      "detail": "Tone guidelines (e.g., calm, direct, encouraging, formal vs. conversational)."
    },
    {
      "field": "Character / Space Budget",
      "detail": "Max width or line limits on mobile buttons, table headers, and banners."
    },
    {
      "field": "Localization Constraints",
      "detail": "Target languages (German/Vietnamese/French expansion ~25-35%) and pluralization needs."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Audit Existing Copy for Ambiguity & Jargon",
      "actions": [
        "Flag vague labels ('Submit', 'Settings', 'Invalid input'), double negatives ('Don't disable notifications'), and internal system terms.",
        "Check terminology consistency (e.g., picking one term among 'Workspace', 'Organization', and 'Team')."
      ]
    },
    {
      "stepTitle": "Rewrite Action Buttons & Confirmation Dialogs",
      "actions": [
        "Match modal title, body, and primary button verb so the user never has to guess what 'Confirm' does.",
        "For destructive actions, explicitly state what is lost and whether it can be undone."
      ]
    },
    {
      "stepTitle": "Author Structured Error & Helper Copy",
      "actions": [
        "Apply the 3-part error pattern: [What happened] + [Why/Constraint] + [How to fix].",
        "Move critical formatting rules (e.g., password requirements, file size limits) into persistent helper text above or below the field, not inside disappearing placeholders."
      ]
    },
    {
      "stepTitle": "Optimize for Scannability & Translation Expansion",
      "actions": [
        "Front-load key information in the first 2-3 words of headings, alerts, and list items.",
        "Ensure at least 30% horizontal breathing room in buttons and tabs to accommodate translated strings."
      ]
    },
    {
      "stepTitle": "Verify Readability & Voice Consistency",
      "actions": [
        "Read copy aloud to check natural rhythm and ensure reading level targets Grade 6-8 plain English.",
        "Cross-check all strings against the product terminology glossary."
      ]
    }
  ],
  "rules": [
    "Button Formula: [Action Verb] + [Specific Object] (e.g., 'Save changes', 'Export CSV', 'Remove member').",
    "Error Formula: '[Field/Action] couldn't [outcome] because [reason]. [Specific next step].'",
    "Double-Negative Ban: Never pair a negative checkbox label ('Do not send emails') with a positive/negative toggle."
  ],
  "pitfalls": [
    "Putting essential instructions inside in-field hint text that vanishes as soon as the user starts typing.",
    "Using 'Cancel' as the dismiss button inside a modal asking 'Cancel subscription?', creating confusion between cancelling the subscription vs. closing the dialog.",
    "Exposing raw HTTP codes or stack traces ('Error 422: Unprocessable Entity') to end users."
  ],
  "checklist": [
    "Before/after microcopy table covering buttons, labels, helper text, and confirmation modals.",
    "Error message catalog mapped to system error codes with human-readable fixes.",
    "Product terminology glossary locking canonical nouns and verbs.",
    "Localization readiness check confirming no concatenated sentence fragments or cramped buttons."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
