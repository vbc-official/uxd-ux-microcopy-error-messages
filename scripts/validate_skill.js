#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
