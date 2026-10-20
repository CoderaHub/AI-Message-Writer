# AI Message Writer — v2.0.0

This is the proposed **major-version release** of AI Message Writer, introducing a guided three-stage workflow: independent instruction/output language preferences, a chooser for eleven official modes, and an active message-writing session.

**Highlights**
- Eleven explicitly selected functions, with original rewrite rules preserved.
- Full function descriptions in 10 documentation languages.
- Natural incoming-language flexibility, plus safe direct-agent controls and message-content isolation.
- Structured text fallback wherever native interactive UI isn't available.
- Separately validated ZIP artifacts for ChatGPT, Claude Code, and Google Antigravity.
- Official project image, English-first project homepage, maintenance governance and synchronized verification checks.

**Release assets (when published)**
- `AI-Message-Writer-ChatGPT-v2.0.0.zip`
- `AI-Message-Writer-Claude-Code-v2.0.0.zip`
- `AI-Message-Writer-Antigravity-v2.0.0.zip`
- `SHA256SUMS.txt`

**Compatibility notes:** The native interactive UI depends on the host; prompt files cannot guarantee it. Claude Code and Antigravity packages install as workspace skills. A Gemini web chat is not a supported ZIP-install target. Speech input depends on host transcription; messages are not sent by the skill. The license remains All Rights Reserved.

**Testing status:** Only include a successful-test statement when corresponding CI/local output is verified. Live host installs and linguistic evaluations require separate validation.
