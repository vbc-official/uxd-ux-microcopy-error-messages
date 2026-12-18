# Writing Clear, Actionable UI Microcopy, Labels, and Error Messages (Viết Microcopy giao diện, nhãn nút và thông báo lỗi rõ ràng, dễ hành động)

> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-ux-microcopy-error-messages` | **License:** MIT

- **EN:** Crafts concise, human-centered interface copy for buttons, form labels, tooltips, confirmations, and error messages that reduce hesitation and prevent user mistakes.
- **VI:** **Viết Microcopy giao diện, nhãn nút và thông báo lỗi rõ ràng, dễ hành động** - Soạn thảo văn bản giao diện ngắn gọn, lấy con người làm trung tâm cho nút bấm, nhãn biểu mẫu, tooltip, hộp thoại xác nhận và thông báo lỗi giúp giảm do dự và phòng tránh thao tác nhầm.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Writing Clear, Actionable UI Microcopy, Labels, and Error Messages** (**Viết Microcopy giao diện, nhãn nút và thông báo lỗi rõ ràng, dễ hành động**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Writing or reviewing UI copy for forms, destructive confirmations, onboarding tooltips, and notifications.
- Replacing robotic error codes or ambiguous 'OK / Cancel' dialogs with clear, outcome-focused choices.
- Establishing a consistent product voice and terminology glossary across engineering and design.

**Sample Prompts (EN / VI):**
- *"Use `uxd-ux-microcopy-error-messages` to execute Writing Clear, Actionable UI Microcopy, Labels, and Error Messages for my current project."*
- *"Áp dụng skill `uxd-ux-microcopy-error-messages` (Viết Microcopy giao diện, nhãn nút và thông báo lỗi rõ ràng, dễ hành động) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Writing Clear, Actionable UI Microcopy, Labels, and Error Messages."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Lead with clarity over cleverness: every label and button should accurately predict what happens next.
- Use specific verb-noun pairs on action buttons (e.g., 'Delete project' / 'Keep project', not 'Yes' / 'No').
- Write error messages with empathy and utility: state what failed, why, and the exact fix without blaming the user.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **UI Context & Trigger** | Where the copy appears (button, modal, inline validation, toast, tooltip) and what triggered it. |
| **Brand Voice Attributes** | Tone guidelines (e.g., calm, direct, encouraging, formal vs. conversational). |
| **Character / Space Budget** | Max width or line limits on mobile buttons, table headers, and banners. |
| **Localization Constraints** | Target languages (German/Vietnamese/French expansion ~25-35%) and pluralization needs. |

**Sample JSON Payload (`input.json`):**
```json
{
  "UI Context & Trigger": "<Where the copy appears (button, modal, inline va>",
  "Brand Voice Attributes": "<Tone guidelines (e.g., calm, direct, encouraging>",
  "Character / Space Budget": "<Max width or line limits on mobile buttons, tabl>",
  "Localization Constraints": "<Target languages (German/Vietnamese/French expan>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Audit Existing Copy for Ambiguity & Jargon
  - Flag vague labels ('Submit', 'Settings', 'Invalid input'), double negatives ('Don't disable notifications'), and internal system terms.
  - Check terminology consistency (e.g., picking one term among 'Workspace', 'Organization', and 'Team').

### Step 2: Rewrite Action Buttons & Confirmation Dialogs
  - Match modal title, body, and primary button verb so the user never has to guess what 'Confirm' does.
  - For destructive actions, explicitly state what is lost and whether it can be undone.

### Step 3: Author Structured Error & Helper Copy
  - Apply the 3-part error pattern: [What happened] + [Why/Constraint] + [How to fix].
  - Move critical formatting rules (e.g., password requirements, file size limits) into persistent helper text above or below the field, not inside disappearing placeholders.

### Step 4: Optimize for Scannability & Translation Expansion
  - Front-load key information in the first 2-3 words of headings, alerts, and list items.
  - Ensure at least 30% horizontal breathing room in buttons and tabs to accommodate translated strings.

### Step 5: Verify Readability & Voice Consistency
  - Read copy aloud to check natural rhythm and ensure reading level targets Grade 6-8 plain English.
  - Cross-check all strings against the product terminology glossary.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Button Formula: [Action Verb] + [Specific Object] (e.g., 'Save changes', 'Export CSV', 'Remove member').
- Error Formula: '[Field/Action] couldn't [outcome] because [reason]. [Specific next step].'
- Double-Negative Ban: Never pair a negative checkbox label ('Do not send emails') with a positive/negative toggle.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Putting essential instructions inside in-field hint text that vanishes as soon as the user starts typing.
- [!] Using 'Cancel' as the dismiss button inside a modal asking 'Cancel subscription?', creating confusion between cancelling the subscription vs. closing the dialog.
- [!] Exposing raw HTTP codes or stack traces ('Error 422: Unprocessable Entity') to end users.

### Verification Checklist
- [ ] Before/after microcopy table covering buttons, labels, helper text, and confirmation modals.
- [ ] Error message catalog mapped to system error codes with human-readable fixes.
- [ ] Product terminology glossary locking canonical nouns and verbs.
- [ ] Localization readiness check confirming no concatenated sentence fragments or cramped buttons.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/uxd-ux-microcopy-error-messages.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\uxd-ux-microcopy-error-messages` (Windows) or `~/.gemini/config/plugins/uxd-ux-microcopy-error-messages` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/uxd-ux-microcopy-error-messages/` into `.agents/skills/uxd-ux-microcopy-error-messages` or `.claude/skills/uxd-ux-microcopy-error-messages`.

### Repository Layout / Cấu trúc tệp
```text
uxd-ux-microcopy-error-messages/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/uxd-ux-microcopy-error-messages/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
