# AI Message Writer v2.0.2

AI Message Writer v2.0.2 is a patch release that improves plugin metadata and makes local package creation and installation easier to follow. It retains the eleven-function workflow introduced in v2.0.0 and the activation and direct-control clarifications from v2.0.1.

## Highlights

- The plugin Website field now points to the official [AI Message Writer GitHub repository](https://github.com/Abdulrahman3M/AI-Message-Writer). The repository URL is synchronized across the manifest homepage, repository, and OpenAI interface website metadata.
- The root README now includes a concise Windows PowerShell command sequence for building the platform packages locally.
- New [English](docs/packaging-and-installation.md) and [Arabic](docs/ar/packaging-and-installation.md) guides explain prerequisites, each build command, generated files, checksum inspection, platform-specific installation, troubleshooting, and GitHub Release publication.
- All ten localized user guides link to the detailed package guide.
- The GitHub Actions workflow now uploads build artifacts from the package builder's actual `dist/` output directory.

## The 11 selectable functions

1. **Rewrite** — Refines a typed or dictated outgoing message while preserving its material facts and personal voice.
2. **Smart Reply** — Drafts a response from the user's stated reply intent and supplied facts.
3. **Smart Compose** — Develops a short idea or notes into a complete outgoing message without inventing details.
4. **Recipient Awareness** — Adapts wording and formality to an explicitly provided recipient relationship.
5. **Personal Writing Style** — Uses optional examples as confidential session context, without automatic long-term storage.
6. **Platform Profiles** — Adapts formatting for a named destination such as WhatsApp, Telegram, Email, or LinkedIn without sending messages.
7. **Meaning Lock** — Applies stricter preservation to names, dates, amounts, negation, uncertainty, conditions, and chronology.
8. **Advanced Multilingual Writing** — Handles mixed languages and scripts while preserving technical literals and quoted text.
9. **Advanced Tone Control** — Combines compatible tone preferences without adding unsupported facts, promises, or emotions.
10. **Multi-Message Processing** — Processes independent messages separately while preserving their order and boundaries.
11. **Automated Quality Tests** — Runs available structural checks or prepares an evaluation plan, reporting only work actually performed.

## Language and interaction behavior

On explicit activation, the first step asks for Instruction Language and Output Language independently. The user does not configure an input language; comprehension depends on the host model and its recommended input guidance. Next, the skill presents all eleven canonical functions and activates exactly one after selection. While active, ordinary input is treated as message content to process. The user can directly address `AI Message Writer`, `Agent`, or a host agent by name to change settings or issue controls. Native interface widgets depend on the host; a staged text flow remains available. Messages are never sent automatically.

## Distribution files

- `AI-Message-Writer-ChatGPT-v2.0.2.zip`
- `AI-Message-Writer-Claude-Code-v2.0.2.zip`
- `AI-Message-Writer-Antigravity-v2.0.2.zip`
- `SHA256SUMS.txt`

The packages target different host layouts. The Claude Code and Antigravity packages are workspace skills. The Antigravity ZIP is not a Gemini web-chat installer. ChatGPT package import and its Website field depend on a compatible client and may require the client to refresh or reinstall cached plugin details.

## Verification

The project's deterministic tests, package validator, documentation validator, and ZIP integrity checks should be run against the published source. These checks do not verify live installation in a user account, availability of native UI widgets, model behavior, or expert linguistic quality. Review important generated messages before sending.

## License

The project's original All Rights Reserved license remains in effect. A public repository does not change those terms.
