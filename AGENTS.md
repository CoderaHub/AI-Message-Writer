# AGENTS.md — AI Message Writer Maintenance Rules

## Identity and source of truth
- Treat `skills/message-writer/SKILL.md` as the canonical skill contract.
- The sole canonical list of 11 English names, descriptions and order is `skills/message-writer/config/functions.json`. Never rename, abridge, merge or silently remove any mode.
- Validated translations of function names/descriptions are in `skills/message-writer/config/function-localizations.json`. Preserve English canonical names in every interface and use the literal `English Name - Translated Name` format except for English-only interfaces.
- Preserve the original meaning-fidelity, no-message-delivery, no-unrequested-answer, source sample confidentiality, and direct-agent-control rules. Keep language settings independent and user changes explicit.
- Skill instructions request Intelligent UI only where the host offers native controls. Never promise or imitate native interfaces that are unavailable; always maintain a staged text alternative.

## Eight mandatory release/maintenance gates
1. **Version synchronization:** Bump SemVer for every releasable change. Update `VERSION`, `plugin.json`, SKILL title, README, CHANGELOG, all docs' version display, install package names, and public release description consistently. Never label a local archive a published release. Personal Markdown reports and release-note working files are excluded from publication; summarize only public-facing product information in the GitHub Release description when needed.
2. **Documentation parity:** Any shared functional, technical, install or behavioral change must update `README.md` (English root) and corresponding material in all ten `docs/{en,ar,ru,zh-CN,es,fr,pt-BR,hi,bn,id}/README.md`. A language-local typo alone may be corrected locally.
3. **English canonical baseline:** English is the reference language for functional content. If a translated guide introduces a meaningful feature or change, first update the English canonical description, then align all other languages. Require human/native-language review for quality claims.
4. **Package synchronization:** Rebuild all impacted platform-specific ZIPs after changing any skill/prompt/config/reference. Never claim one ZIP installs identically on ChatGPT, Claude Code, Gemini web chat, and Antigravity.
5. **Changelog:** Record all significant changes under the exact version, including limits and known compatibility changes. If project CID changelog is later adopted, update that in addition rather than silently bypassing it.
6. **Link, image and license verification:** Verify the official image relative URL, documentation links, release links, local images, LICENSE, package names, VERSION, and install instructions before release.
7. **Automated validation:** Run `python -m unittest discover -s tests -v`, `python scripts/validate_package.py`, `python scripts/check_docs.py`, `python scripts/package_platforms.py`, and inspect created archives. The workflow must fail for missing translations, incorrect versions, invalid paths, missing files, or bad package structure.
8. **Truthful public claims:** Never invent a platform feature, successful install, native-UI availability, speech recognition, delivered message, code-signing status, language certification, QA pass, or GitHub release. Record deterministic test coverage separately from live LLM/client tests.

## Security and publication
- Keep exactly one principal skill and preserve original reference samples unless consciously deprecated. Never commit secrets, tokens, authentication cookies, personal conversations, or test captures with private data.
- **Owner-only working documents:** `Implementation-Report-*.md` and `RELEASE-NOTES-*.md` are private working documents for the owner. Keep them local only: never commit or push them to GitHub, include them in updated/published project files or package archives, attach them to a Release, or copy their owner-specific content into public release materials. `.gitignore` excludes these patterns to prevent accidental publication. This does not prohibit a separately written, concise public product summary when the owner requests a Release.
- Keep the owner's original All Rights Reserved license unless the owner explicitly approves a change; public GitHub visibility does not by itself mean open-source licensing.
- Do not auto-change the private/public repository visibility. Publish only after source, docs, packages and verification checks pass and an actual release can be created and verified.
- On GitHub release, attach only distribution ZIPs and checksums, not local caches, source ZIP uploads, test temp files or credentials.
- GitHub upload or release capability failure is a release blocker, not evidence of successful publication. Report it precisely.
