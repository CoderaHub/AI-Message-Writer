# Local Plugin Bundle Build and Installation Guide

This guide explains how to build the platform-specific AI Message Writer packages from a local Windows copy of the repository, inspect the resulting files, install each package where the host supports it, and optionally publish a GitHub Release.

## What the build creates

Run the packaging script from the repository root. It reads the version from `VERSION` and writes the generated files to the project's `dist\` directory.

| File | Purpose |
| --- | --- |
| `AI-Message-Writer-ChatGPT-v2.0.3.zip` | ChatGPT plugin package: manifest, icon, skill, references, configuration, examples, and templates. |
| `AI-Message-Writer-Claude-Code-v2.0.3.zip` | Claude Code workspace skill package under `.claude/skills/message-writer/`. |
| `AI-Message-Writer-Antigravity-v2.0.3.zip` | Antigravity workspace skill package under `.agents/skills/message-writer/`. |
| `SHA256SUMS.txt` | SHA-256 checksums for the three distribution ZIPs. |
| `BUILD-MANIFEST.json` | Local build details and the scope of structural validation. It is not a distribution package. |

The ZIPs intentionally differ by host. One ZIP is not a universal installer. In particular, the Antigravity package is not an installer for Gemini web chat.

## Requirements

- Windows 10 or later with PowerShell.
- Python 3.10 or later available as `python` in PowerShell.
- PyYAML 6.0.3 for reading the skill's YAML metadata during checks.
- A local clone or extracted copy of the complete project. Keep the repository's folder structure intact.

To check Python:

```powershell
python --version
```

If PowerShell says that `python` cannot be found, install Python and enable its PATH option, then open a new PowerShell window. If this machine uses the Python launcher instead, `py -3 --version` checks for an installed version; use `py -3` in place of `python` in the commands below.

## Build the packages in PowerShell

1. Open PowerShell.
2. Change to the folder containing `README.md`, `VERSION`, `plugin.json`, `scripts\`, and `skills\`. Replace the sample path with the actual folder on your computer:

   ```powershell
   Set-Location -LiteralPath 'C:\path\to\AI Message Writer'
   ```

3. Install the validator dependency. This is needed for package checks, not for using the plugin itself:

   ```powershell
   python -m pip install PyYAML==6.0.3
   ```

4. Run the project tests and validation checks:

   ```powershell
   python -m unittest discover -s tests -v
   python scripts\validate_package.py
   python scripts\check_docs.py
   ```

5. Build all three host-specific ZIP files:

   ```powershell
   python scripts\package_platforms.py
   ```

   The script runs source-package and documentation validation before building. It then checks ZIP integrity, duplicate names, safe archive paths, the expected skill layout, required function configuration, plugin manifest version, and absence of a packaged `.env` file.

6. List the generated files and view the checksum file:

   ```powershell
   Get-ChildItem -LiteralPath .\dist -File
   Get-Content -LiteralPath .\dist\SHA256SUMS.txt
   ```

7. Optionally recompute a ZIP's checksum in PowerShell. Compare the `Hash` value with the line for the same filename in `SHA256SUMS.txt`:

   ```powershell
   Get-FileHash -Algorithm SHA256 -LiteralPath .\dist\AI-Message-Writer-ChatGPT-v2.0.3.zip
   ```

The version in all generated filenames comes from `VERSION`; do not rename only the ZIP files to represent a different version. To prepare a later patch release, update and synchronize the project version, documentation, changelog, and plugin manifest first, then rebuild the packages. If you publish a Release, write its public description in GitHub; keep private working-note files out of the repository and release assets.

## Install a generated package

### ChatGPT plugin package

Use `AI-Message-Writer-ChatGPT-v2.0.3.zip` only in a ChatGPT plugin or plugin-import flow that supports installing this package format. Available import methods vary by account and client; placing the ZIP in a normal chat does not install it. After installation or update, explicitly activate AI Message Writer. The expected setup order is Language Preferences, then Choose a Function, then Active Writing Mode. If the client does not expose interactive controls, follow the staged text choices.

To inspect the package before importing it, list its contents in PowerShell:

```powershell
Expand-Archive -LiteralPath .\dist\AI-Message-Writer-ChatGPT-v2.0.3.zip -DestinationPath .\dist\inspect-chatgpt
Get-ChildItem -LiteralPath .\dist\inspect-chatgpt -Recurse -File
```

The package contains a `plugin.json` with an `extensions.com.openai.interface.websiteURL` value pointing to the project repository. Clients that read this interface field can display the GitHub repository as the plugin Website. A client may cache listing details; if the Website still shows as unavailable, reinstall or refresh the package in that client's supported plugin management flow.

### Claude Code workspace skill

Extract `AI-Message-Writer-Claude-Code-v2.0.3.zip` into the root of the project where you use Claude Code. The archive places the skill at:

```text
.claude/skills/message-writer/SKILL.md
```

In PowerShell, from that project root:

```powershell
Expand-Archive -LiteralPath 'C:\path\to\AI-Message-Writer-Claude-Code-v2.0.3.zip' -DestinationPath .
Test-Path .\.claude\skills\message-writer\SKILL.md
```

Open Claude Code in that project and invoke `/message-writer` when skills are supported by the installed version. To update, preserve any local edits you want to keep, then replace the old skill directory with the new package contents.

### Google Antigravity workspace skill

Extract `AI-Message-Writer-Antigravity-v2.0.3.zip` into the root of the Antigravity workspace. The archive places the skill at:

```text
.agents/skills/message-writer/SKILL.md
```

In PowerShell, from that workspace root:

```powershell
Expand-Archive -LiteralPath 'C:\path\to\AI-Message-Writer-Antigravity-v2.0.3.zip' -DestinationPath .
Test-Path .\.agents\skills\message-writer\SKILL.md
```

Open Antigravity for that workspace and invoke `/message-writer` when supported. This workspace skill archive does not install into Gemini web chat.

## Publish the ZIPs as a GitHub Release

Package creation is local. To make downloads available to other users, first push the reviewed source and version tag to the intended repository. Confirm the `main` branch contains the version used to build the archives. Then authenticate GitHub CLI once if needed:

```powershell
gh auth status
gh auth login
```

From the repository root, create a release and attach the three ZIPs plus checksums:

```powershell
gh release create v2.0.3 `
  .\dist\AI-Message-Writer-ChatGPT-v2.0.3.zip `
  .\dist\AI-Message-Writer-Claude-Code-v2.0.3.zip `
  .\dist\AI-Message-Writer-Antigravity-v2.0.3.zip `
  .\dist\SHA256SUMS.txt `
  --title 'AI Message Writer v2.0.3' `
  --generate-notes `
  --target main
```

After the command completes, visit the repository's Releases page and check the tag, title, release notes, and all four attached files. Download at least one ZIP and compare its SHA-256 hash with the corresponding checksum. A successful local build alone does not mean the release was uploaded. Do not attach `BUILD-MANIFEST.json`, source archives, temporary files, or credentials.

## Common problems

| Symptom | What to check |
| --- | --- |
| `python` is not recognized | Install Python with PATH enabled, reopen PowerShell, or use `py -3`. |
| `ModuleNotFoundError: No module named 'yaml'` | Run `python -m pip install PyYAML==6.0.3` in the same Python environment. |
| A validator reports a version mismatch | Compare `VERSION`, `plugin.json`, the skill configuration, and all localized guide version displays. Fix the source files, then rebuild; do not edit the ZIP to hide the mismatch. |
| Documentation validation fails | Read the language and function named in the error. Restore required sections, translations, or local links before packaging. |
| A ZIP or SHA file is missing | Ensure `python scripts\package_platforms.py` completed successfully and inspect the final PowerShell error and exit code. |
| `gh auth status` fails | Complete `gh auth login` for the GitHub account with permission to publish releases in this repository. Never paste a token into the project files or a chat. |
| GitHub release upload fails | Treat it as unpublished until the Releases page shows the tag and all four assets. Check account/repository access and retry only after resolving the reported failure. |

## Verification limits

The local scripts verify deterministic project structure, documentation, and ZIP contents. They do not install the plugin into a live ChatGPT, Claude Code, or Antigravity account, prove that native UI controls are available, or certify translation quality. Test the package in the target client before describing a live installation as successful.
