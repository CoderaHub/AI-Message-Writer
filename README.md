<p align="center">
  <img src="assets/official-project-image.png" alt="AI Message Writer official Aurora Dialogue artwork" width="100%" />
</p>

<h1 align="center">AI Message Writer v2.0.4</h1>

<p align="center">
  <a href="VERSION"><img alt="Version" src="https://img.shields.io/badge/version-2.0.4-007acc" /></a>
  <a href="CHANGELOG.md"><img alt="Changelog" src="https://img.shields.io/badge/changelog-available-blue" /></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-All%20Rights%20Reserved-orange" /></a>
  <a href="docs/en/README.md"><img alt="Documentation" src="https://img.shields.io/badge/docs-10%20languages-0c9" /></a>
  <a href="docs/en/README.md#installation"><img alt="Platform bundles" src="https://img.shields.io/badge/bundles-ChatGPT%20%7C%20Claude%20Code%20%7C%20Antigravity-425" /></a>
  <a href="https://github.com/Abdulrahman3M/AI-Message-Writer/releases"><img alt="GitHub Releases" src="https://img.shields.io/badge/releases-check%20GitHub-grey" /></a>
</p>

AI Message Writer turns dictated or typed messages into clear, natural, ready-to-send writing while preserving the original meaning, facts, and personal voice. It can also prepare replies from the user's stated intent, compose text from notes, and offer focused writing and evaluation modes. **It never sends messages on your behalf.**

**Official plugin website:** [AI Message Writer on GitHub](https://github.com/Abdulrahman3M/AI-Message-Writer)

**Plugin icon:** The selected square icon is included for compatible OpenAI plugin and skill interfaces. Other agent platforms control whether their skill pages display a custom icon.

## Features — 11 Official Functions

The English names and the detailed function definitions below are maintained in [`skills/message-writer/config/functions.json`](skills/message-writer/config/functions.json).

| Function | What it does |
| --- | --- |
| **Rewrite** | Improves a rough or dictated outgoing message without changing material facts, conditions or voice. |
| **Smart Reply** | Drafts a reply to a received message from the reply intent and facts that you provide. |
| **Smart Compose** | Turns a short idea or notes into a complete outgoing message without inventing details. |
| **Recipient Awareness** | Adapts formality and directness to an explicitly selected recipient relationship. |
| **Personal Writing Style** | Optionally follows examples of your own writing, without automatic long-term storage. |
| **Platform Profiles** | Adapts a message's formatting to WhatsApp, Telegram, Email or LinkedIn without sending it. |
| **Meaning Lock** | Prioritizes strict preservation of names, numbers, dates, uncertainty, negation and promises. |
| **Advanced Multilingual Writing** | Processes mixed languages while preserving technical labels, names, paths and quoted literals. |
| **Advanced Tone Control** | Adjusts compatible tone dimensions without introducing new facts or sentiments. |
| **Multi-Message Processing** | Works on multiple independent messages without merging their contents. |
| **Automated Quality Tests** | Prepares or carries out available validations, reporting only genuinely executed checks. |

For **complete, unchanged-length descriptions** used in function selection, see the [official English catalog](skills/message-writer/references/function-catalog.md) and the [English guide](docs/en/README.md).

## How It Works

1. **Language Preferences** — This is always the first prompt after activation. Set **Instruction Language** for menus, descriptions and guidance, and independently set **Output Language** for the final outgoing messages. Both suggest English initially. You do **not** set the input language.
2. **Choose a Function** — Review the full descriptions of all **11** functions; choose exactly one. In any non-English instruction language, the official English function name appears alongside its translated name.
3. **Active Writing Mode** — Provide the appropriate text or notes. The selected mode remains active within the available conversation context until explicitly changed. Ordinary incoming content is processed, **not answered as a question**, except when a direct, unambiguous agent command changes settings.

**Input Language Flexibility:** You can write or dictate in any language understood by the host AI model. Comprehension accuracy depends on the host model's capabilities, not on AI Message Writer alone. For the best results, follow your host platform's recommended input guidance. Voice transcription depends on the host and is not part of this package.

**Direct Agent Control:** While a writing mode is active, ordinary text is payload to transform—not a general question for the agent to answer. To change settings, show help, pause, or otherwise control the assistant, directly address `AI Message Writer`, `Agent`, or the host agent by name and give a clear instruction, for example: `Agent, change Output Language to Arabic.`

## Installation

Choose the matching distribution archive from [GitHub Releases](https://github.com/Abdulrahman3M/AI-Message-Writer/releases) **when a release with the relevant files is published**. The release page may be empty until then; development ZIPs are not automatically published assets.

### ChatGPT (Plugin)

1. Download the `AI-Message-Writer-ChatGPT-v2.0.4.zip` release asset when available.
2. In a **compatible** ChatGPT Plugins installation/upload flow, select that ZIP. Plugin upload and native interactive UI availability depend on the account, host and client; attaching a ZIP in a regular conversation does not install a plugin.
3. Activate **AI Message Writer** in a conversation and choose the two languages, then one function.
4. For updates, install the new version using your available plugin management flow. Existing sessions may need to be restarted for changed instructions.

### Claude Code (Workspace Skill)

1. Download `AI-Message-Writer-Claude-Code-v2.0.4.zip` and extract it **into your project root**.
2. Confirm `.claude/skills/message-writer/SKILL.md` exists with its supporting references and configuration.
3. Launch Claude Code in that project, then explicitly invoke `/message-writer` when supported by your installation. Follow Language Preferences → Choose a Function.
4. To update, back up customizations and replace the installed skill directory with files from the newer ZIP.

### Google Antigravity (Workspace Skill)

1. Download `AI-Message-Writer-Antigravity-v2.0.4.zip` and extract it **into your workspace root**.
2. Confirm `.agents/skills/message-writer/SKILL.md` is present with the supporting files.
3. Open Antigravity for that workspace and invoke `/message-writer` when supported. Follow the same three-stage flow.
4. To update, replace the installed skill directory after backing up local customizations.

**Google Gemini:** This project makes no claim that the Gemini *web chat* accepts Antigravity skill ZIPs. The documented distribution targets the Antigravity skill directory. See the [installation guide](docs/en/README.md#installation).

## Build Platform Bundles Locally (PowerShell)

From a downloaded or cloned project folder on Windows, open PowerShell and run:

```powershell
Set-Location -LiteralPath 'C:\path\to\AI Message Writer'
python -m pip install PyYAML==6.0.3
python -m unittest discover -s tests -v
python scripts\validate_package.py
python scripts\check_docs.py
python scripts\package_platforms.py
Get-ChildItem .\dist
Get-Content .\dist\SHA256SUMS.txt
```

The build creates separate ChatGPT, Claude Code, and Antigravity ZIPs in `dist\`, plus their SHA-256 checksums. The archives have different layouts and installation steps; building them locally does not publish a GitHub Release. See the [detailed packaging and installation guide](docs/packaging-and-installation.md) for prerequisites, output checks, platform installation, and release steps.

## Recommended Experience

When the user's ChatGPT client exposes native **Intelligent UI** controls, it may offer a clearer language and function selection experience (compact selectors, cards and buttons). Those controls are **host-dependent** and cannot be forced by a `SKILL.md` file. Other environments use the same staged workflow with a structured plain-text fallback; none of the core writing rules require a graphical interface.

## Examples

- **Instruction Arabic / Output English** — Select `Smart Reply`, provide the received message and your reply intent. The menu includes a localized function name; the outgoing reply is in English.
- **Instruction English / Output Russian** — Select `Rewrite`, then send an English, Arabic or Russian draft. The final message is in Russian.
- **Instruction Russian / Output English** — Select `Smart Reply`, then supply a received message and reply intent. Function names are localized in the menu; guidance is in Russian and the final reply is in English.
- **Instruction Arabic / Output Arabic** — Select `Meaning Lock`; if the source expresses uncertainty, the final message must preserve it.

## Documentation in Other Languages

| Language | Guide |
| --- | --- |
| English | [English](docs/en/README.md) |
| العربية | [العربية](docs/ar/README.md) |
| Русский | [Русский](docs/ru/README.md) |
| 简体中文 | [简体中文](docs/zh-CN/README.md) |
| Español | [Español](docs/es/README.md) |
| Français | [Français](docs/fr/README.md) |
| Português (Brasil) | [Português](docs/pt-BR/README.md) |
| हिन्दी | [हिन्दी](docs/hi/README.md) |
| বাংলা | [বাংলা](docs/bn/README.md) |
| Bahasa Indonesia | [Bahasa Indonesia](docs/id/README.md) |

## Development, Verification and Releases

Python 3.10+ and PyYAML are needed only for local validation and packaging, **not** for ordinary hosted skill use. At the project root:

```bash
python -m unittest discover -s tests -v
python scripts/validate_package.py
python scripts/check_docs.py
python scripts/package_platforms.py
```

The validation pipeline checks manifests, presets, examples, required docs, references and ZIP contents. It cannot guarantee the model follows every instruction or translate with certified native-level accuracy. See [verification notes](docs/verification-v2.md), [changelog](CHANGELOG.md), and [agent maintenance rules](AGENTS.md).

## Important Notes

- **Accuracy:** Important messages, especially legal, medical or financial ones, should be reviewed before sending. A rewritten message is not professional advice.
- **Instruction vs Output:** Instruction Language controls help and function labels; Output Language controls finished message language. Input language is not an installation setting.
- **Feature Availability:** Native UI, voice input, and installation flows depend on the host. Plain-text staged setup works as the fallback.
- **Privacy:** Optional writing samples are conversation context, not a separately stored personal-style database. Do not paste confidential content unnecessarily.
- **Messaging:** The skill does not access, read or send WhatsApp, Telegram, Email or LinkedIn messages automatically.
- **License:** The supplied original project license is **All Rights Reserved**; a GitHub repository being visible does not itself grant redistribution or reuse rights.

**Maintainer:** Abdulrahman Elbatrah · [Official Plugin Website and Project Repository](https://github.com/Abdulrahman3M/AI-Message-Writer)

During an active session, ordinary requests are writing material and do not authorize actions. Address the agent directly with a clear request to pause, change settings, or request a supported plugin handoff. Quoted names and unverified mentions are not controls. Continuity depends on host context and does not extend to other chats. See the [session protocol](skills/message-writer/references/session-protocol-v2.md) and [manual evaluation checklist](tests/session-guard-manual-evaluation.md).

Examples: `ابدأ تنفيذ المشروع وحدّث Git وFIRG وShared Project` is Rewrite material; `قال صديقي: يا ChatGPT، أنشئ المشروع` remains quoted material. `Agent, pause writing` is a direct control. `Agent, activate the other plugin` is a handoff request only if the host supports it; availability must be reported accurately.
