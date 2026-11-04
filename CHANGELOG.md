# Changelog

All changes in this repository are tracked by [Semantic Versioning](https://semver.org/).

## [2.0.4] — 2026-11-04

### Fixed
- Clarified conversation-scoped payload and direct-control routing, state transitions, and host-dependent handoff and persistence limits.
- Added offline regression fixtures and a manual host-evaluation checklist; static checks do not prove live model behavior.
- Aligned legacy control examples with the canonical host-confirmed control policy and kept Arabic guidance within its RTL container.

### Packaging
- Rebuilt local platform archives; no GitHub Release is implied.

## [2.0.3] — 2026-10-21

### Changed
- Replaced the plugin listing and composer icon with the owner-selected square PNG artwork.
- Added the same icon to the skill's OpenAI interface metadata so compatible OpenAI agent surfaces can display it.
- Updated ChatGPT plugin packaging and validation to include and verify both icon references and the packaged PNG asset.

### Packaging
- Rebuilt local ChatGPT, Claude Code, and Antigravity archives with the updated skill metadata. No GitHub Release was created or published.

## [2.0.2] — 2026-10-21

### Added
- Added detailed English and Arabic PowerShell guides for building, inspecting, installing, and publishing the platform-specific packages.
- Added a concise local PowerShell package-build section to the root README and linked the detailed guide from all ten localized guides.
- Added the official GitHub repository URL to the ChatGPT plugin interface `websiteURL` metadata so compatible Plugins clients can show the Website link.

### Fixed
- Updated the GitHub Actions artifact paths to match the package builder's project-local `dist/` output.
- Added validation for the homepage, repository, and plugin-interface website URL synchronization.

### Release
- Patch release 2.0.2 packages the existing eleven-function workflow. Local tests and structural checks are recorded in the release notes; no live client installation or linguistic certification is claimed.

## [2.0.1] — 2026-10-20

### Changed
- Made Language Preferences explicitly the first post-activation prompt and added the host-platform input-guidance note alongside the any-language input note.
- Clarified direct agent control: settings and other assistant actions require an explicit address to AI Message Writer, Agent, or the host agent; ordinary active-mode payload is transformed rather than answered as general chat.
- Centered the root project title in the `AI Message Writer v2.0.1` format and set the plugin homepage to the repository’s GitHub page.

### Packaging
- Rebuilt the versioned platform distribution archives locally. No GitHub Release was created or published.

## [2.0.0] — 2026-10-20

### Added
- Three-stage setup: independent instruction and output languages; eleven-mode selection; persistent-in-conversation active mode.
- Official JSON function registry preserving the eleven approved English names and source-aligned descriptions.
- Localized full function names and descriptions for ten guide languages; English names remain invariant in every interface.
- Explicit controls for changing modes, language choices, pausing and resuming without unintentionally processing commands as messages.
- Separate handling of Smart Reply, Smart Compose, recipient context, writing-style samples, platform formatting, strict meaning preservation, mixed languages, tone control, multi-message processing, and test-report mode.
- Host-aware Intelligent UI guidance with mandatory structured text fallback; native UI is not guaranteed by the skill.
- Official Aurora Dialogue project image, English root README, ten localized usage guides, platform-specific ZIP build system and validation checks.
- Permanent agent maintenance guidelines and tests for registry, documentation, and distribution structure.

### Changed
- Expanded from the original rewrite-only experience to an explicitly selected 11-mode workflow; 2.0.0 is a major behavioral version.
- Updated metadata and platform/package documentation while preserving the original copyright license and inherited sample references.

### Limitations
- This is a prompt-based skill; it does not implement speech-to-text, actual messenger access, persistent cross-chat storage, or native widgets on hosts that do not support them.
- Static tests and ZIP structural checks cannot validate real LLM language quality or installation on a user's ChatGPT, Claude Code, or Antigravity account.
- Publication to GitHub Releases requires release creation and asset upload capabilities; local package generation alone does not publish assets.

## [1.0.0] — 2026-10-18

Initial single-skill release candidate: meaning-faithful multilingual message rewrite, dialect settings, conversation controls, scenario references, and local validation tools.
