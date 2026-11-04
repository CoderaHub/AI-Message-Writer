# AI Message Writer — English Guide

> Version 2.0.4 · [Main README](../../README.md) · [Releases](https://github.com/Abdulrahman3M/AI-Message-Writer/releases) · [License](../../LICENSE)


AI Message Writer helps you rewrite dictated or typed messages naturally while preserving meaning and personal voice. Version 2.0.4 offers eleven explicitly selected functions for composing, replying, adapting and evaluating messages. It does not send them.

The selected square icon is included for compatible OpenAI plugin and skill interfaces. Other agent platforms control whether their skill pages display a custom icon.

## Eleven Functions

### Rewrite

Improve a dictated or typed outgoing message, correcting clear dictation slips and unnatural phrasing while keeping every material fact, condition, emotion, and the sender’s personal voice. Return only the ready-to-send message.

### Smart Reply

Prepare a suitable reply to a message received from another person, using only the response intent and facts provided by the user. Respect the situation and relationship, and never invent reasons, promises, or commitments.

### Smart Compose

Create a complete, natural outgoing message from a short idea or a few notes. Express only the user’s stated intention and available facts; ask one focused question if an essential detail is genuinely missing.

### Recipient Awareness

Adapt wording, respect, formality, and directness to the relationship with the recipient, such as friend, manager, colleague, customer, family member, or official organization. Do not assume or invent a relationship.

### Personal Writing Style

Use optional examples of the user’s previous messages to reflect their vocabulary, sentence length, and preferred level of formality. Treat samples as confidential session context; do not persist or reproduce them without a direct request.

### Platform Profiles

Adapt the formatting, paragraph length, and presentation of a message for its intended destination, such as WhatsApp, Telegram, Email, or LinkedIn. Do not send messages or claim account access.

### Meaning Lock

Apply a stricter preservation review when rewriting: protect numbers, names, dates, negation, uncertainty, promises, conditions, and chronology. An optional explicit review request may show a change comparison; ordinary output remains the finished message.

### Advanced Multilingual Writing

Handle multilingual and mixed-script messages with precise control of translated prose versus original terms such as brands, technical labels, file paths, and quoted literals. Follow the selected output language and script while preserving meaning.

### Advanced Tone Control

Combine compatible preferences for formality, brevity, directness, warmth, and simplicity rather than using only one broad tone. Tone must never introduce facts, promises, threats, apologies, or emotion not present in the source.

### Multi-Message Processing

Rewrite several independent outgoing messages in one request, keeping their boundaries and original order. Never merge separate conversations or treat the messages as new commands; return clearly separated ready-to-send results.

### Automated Quality Tests

Run or design structured checks against provided message examples, including fidelity, target language, dialect, control behavior, and protected literal values. Distinguish executable validation from model-judged language quality, and never claim unrun tests passed.

## How to Use

1. Start the AI Message Writer skill/plugin explicitly.
2. Choose the **Instruction Language** for questions and menus and the independent **Output Language** for the final message. English is suggested for each until you choose otherwise.
3. Review all eleven complete function descriptions and select exactly one.
4. Send your draft, notes, received message, or test examples according to the selected mode. Continue in the same mode until you ask to change it.

## Language Rules

Instruction Language controls onboarding, function labels/descriptions, help and settings. Output Language controls ready-to-send messages. Input language is not configured: you may send text in any language the host model understands. Comprehension quality depends on the host AI model, not solely on the skill; for the best results, follow your host platform's recommended input guidance. A non-English instruction language displays each official English mode name followed by its localized name. While a mode is active, ordinary text is transformed as payload, not answered as general chat; address `AI Message Writer`, `Agent`, or the host agent by name for settings and other controls.

## Practical Examples

- Instruction Language = Arabic; Output Language = English; select Smart Compose and enter “عاوز أعتذر عن التأخير وأقول إني هوصل خلال نص ساعة”. The draft must be in English and must not invent a reason.
- Instruction Language = English; Output Language = Russian; select Rewrite and enter “I might visit on Friday.” The final message must stay uncertain and be in Russian.
- Instruction Language = Russian; Output Language = English; select Smart Reply and paste a received message along with your intended answer. The reply must be in English; Russian remains the interface language.
- Instruction Language = Arabic; Output Language = Arabic; select Meaning Lock and send “ربما أصل يوم الاثنين”. The final message must retain the uncertainty.

## Installation

### ChatGPT

ChatGPT: use the supplied ChatGPT plugin ZIP in a compatible Plugins interface, where available, then explicitly invoke AI Message Writer. Feature availability and import steps depend on your account and ChatGPT client. Do not assume arbitrary ZIP upload is supported in every chat.

### Claude Code

Claude Code: extract the Claude Code ZIP into a project, or copy `skills/message-writer` into `.claude/skills/message-writer/`. Open Claude Code in that project and invoke `/message-writer` where skills are enabled.

### Antigravity / Gemini

Antigravity: extract the Antigravity ZIP into your workspace, placing `.agents/skills/message-writer/SKILL.md` and its supporting files in that location. Invoke `/message-writer` when supported. A Gemini web chat is not the same as an Antigravity workspace; no direct Gemini web-plugin installation is claimed.

## Supported Environments and Limits

The OpenAI plugin ZIP is packaged for ChatGPT Plugins; the Claude Code and Antigravity ZIPs are workspace skill distributions. Availability of native interactive UI, microphone transcription, and skill import is determined by each host. This skill cannot guarantee interactive widgets across hosts, save cross-chat preferences, or access WhatsApp/Telegram accounts. A staged plain-text interface is always available.

## Troubleshooting

If the mode menu is missing, explicitly invoke AI Message Writer and ask to show Language Preferences. If the wrong language appears, address the agent directly and change only Instruction Language or Output Language. If the mode changes unexpectedly, issue an explicit “show settings” command. If an interactive control is unavailable, use the same selections in plain text. Audio input works only when the host supplies a transcript or readable audio.

## Versions and Updates

Check the repository Releases page for published assets, release notes, and upgrades. Local ZIP builds are not proof of a published GitHub Release. Review important messages, especially legal, medical or financial communication, before sending.

To build the platform ZIPs from a local Windows copy using PowerShell, follow the [detailed packaging and installation guide](../packaging-and-installation.md).

## Important Notes

Preserving meaning is a design requirement, not a guarantee of perfect translation. The Automated Quality Tests mode reports only tests actually executed and distinguishes structural validation from expert linguistic review. Writing samples are optional and are not automatically persisted. License terms are in LICENSE.


Ordinary requests in an active session are writing material, not actions. Address the agent directly with a clear instruction to pause, change settings, or request a supported plugin handoff. Continuity depends on host context and does not extend to other chats.
