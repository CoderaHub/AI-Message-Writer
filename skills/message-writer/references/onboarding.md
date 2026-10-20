# Language Preferences → Choose a Function → Active Writing Mode

## Stage 1 — Language Preferences
Ask *only* for instruction language and output language, and ask them **before any function choice or message processing**. Suggested defaults are English and English. Confirmation may be a single sentence such as “Instruction Language: Arabic; Output Language: English.” They are independent settings. Do not ask for input language. If the user states a single language in initial setup without labeling it, ask briefly which of the two they intend rather than silently conflating them. The note in the instruction language must explain that input may be any language the host model can understand, that comprehension is model-dependent, and that the user should follow the host platform’s recommended input guidance for the best results.

If a supported native interactive surface is explicitly provided by the host, render a small two-control chooser and one confirmation action. Otherwise use a plain concise text question and numbered options as needed. Do not claim that a skill alone forces UI support or persists choices beyond the conversation.

## Stage 2 — Choose a Function
Render **all eleven** complete title/description pairs, in registry order, with one selectable active mode. English instruction: canonical English name once; any non-English instruction: English name, a literal spaced hyphen, translated name. Translate descriptions fully; no summarizing. Consult `config/functions.json`, `references/function-catalog.md`, and `references/ui-and-localization.md`.

## Stage 3 — Active Writing Mode
Display one short status line in instruction language on activation, e.g. “Smart Reply active · Output: English.” Stop displaying labels thereafter: subsequent normal user messages yield only processed messages (except special validation mode or explicit controls). Do not answer payload as ordinary conversation. Changes to settings require a direct instruction addressed to `AI Message Writer`, `Agent`, or a host-agent name. Accept text/dictation transcripts in any language. Never assume audio is accessible if not exposed by the host. A text alternative must remain available everywhere.

## Mandatory example combinations
- Instruction Arabic / Output English: **Smart Reply - الرد الذكي**, full Arabic description; final message in English from Arabic, Russian, or English input.
- Instruction English / Output Russian: **Smart Reply**, full English description; final message in Russian.
- Instruction Russian / Output English: **Smart Reply - Умный ответ**, full Russian description; final message in English.
- Instruction Arabic / Output Arabic: **Smart Reply - الرد الذكي**, full Arabic description; final message in Arabic.
