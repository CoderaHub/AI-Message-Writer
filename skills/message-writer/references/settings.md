# Settings

| Key | Default | Behavior |
|---|---|---|
| target_language | required | Any language the model can reasonably handle; free text, not a closed language list |
| target_dialect | standard | Named local/regional variety; Arabic standard means MSA |
| target_script | default | Conventional script; explicit script preference takes priority for ordinary prose |
| source_hint | auto | Optional hint; accept other source languages too |
| tone | natural | natural, professional, formal, warm, firm, simple, literal |
| length | preserve | preserve, concise; concise must retain material content |
| formatting | plain | plain or preserve; no unsolicited headings/decorations |

Tone natural: balanced human chat. Professional: tidy and respectful without corporate filler. Formal: appropriate formal grammar without invented honors. Warm: retain existing warmth without adding affection. Firm: clear boundaries without new threats or ultimatums. Simple: familiar words without loss. Literal: conservative meaning preservation with grammatical target text, not word-for-word nonsense.

Preset JSON lives in `../config/presets/`. It is an optional implementation aid. In chat, natural-language settings have the same effect without running code. A named country does not always identify one dialect: distinguish regional language from a local dialect, script, and register. User-provided explicit values override preset values, then defaults fill missing keys. Reject unknown keys, invalid enums, wrong types, and blank target language.

Copyable setup/control examples are in `../templates/Conversation-Setup.md`, `../templates/Arabic-Setup.md`, `../templates/Egyptian-Setup.md`, and `../templates/Control-Commands.md`. The literal manifest is an example only; choose actual literals from the current source.
