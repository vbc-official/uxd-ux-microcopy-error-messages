#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="283"
SKILL_SLUG="uxd-ux-microcopy-error-messages"
REPO_URL="https://github.com/vbc-official/uxd-ux-microcopy-error-messages.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "UI Context & Trigger" "Where the copy appears (button, modal, inline validation, toast, tooltip) and what triggered it."
  printf '  - %s: %s\n' "Brand Voice Attributes" "Tone guidelines (e.g., calm, direct, encouraging, formal vs. conversational)."
  printf '  - %s: %s\n' "Character / Space Budget" "Max width or line limits on mobile buttons, table headers, and banners."
  printf '  - %s: %s\n' "Localization Constraints" "Target languages (German/Vietnamese/French expansion ~25-35%) and pluralization needs."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Before/after microcopy table covering buttons, labels, helper text, and confirmation modals."
  printf '%s\n' "2. [ ] Error message catalog mapped to system error codes with human-readable fixes."
  printf '%s\n' "3. [ ] Product terminology glossary locking canonical nouns and verbs."
  printf '%s\n' "4. [ ] Localization readiness check confirming no concatenated sentence fragments or cramped buttons."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
