# UI and localization invariants

Native interactive UI is **conditional** on host/tool availability; no skill can force DIL components in ChatGPT or import them into Claude/Gemini. On a host offering native selectors, present stages separately, with no oversize configuration form or all-at-once controls. Never fabricate a UI interaction or state update. Text fallback is mandatory and equivalent.

The canonical function list, order, spelling, and full English descriptions are in `config/functions.json`. `references/function-catalog.md` includes full interface-language translations. For unsupported interface languages translate descriptions faithfully from the registry, preserving all qualifications and English names exactly.

Format function name:
- English instruction language: `Smart Reply`
- Arabic instruction language: `Smart Reply - الرد الذكي`
- Russian instruction language: `Smart Reply - Умный ответ`
- Other non-English: `Official English Name - Translated Name`
Avoid using Unicode hidden direction markers in generated writing or translated names. Prefer RTL container/display support where the host provides it; otherwise preserve logical Unicode order.

Do not change the English canonical name based on translation, synonyms, style, or case; English names must be stable in all surfaces. Function descriptions must **never** be shortened for the selection screen, even on small displays; use scroll or collapsible cards if supported, not truncation. A lightweight single-line activation status replaces the screen after selection. Stage 1 shows just two language controls and a concise input-flexibility note.
