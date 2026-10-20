# Dictation and audio

ChatGPT or another host supplies voice input/transcription. This skills-only plugin has no microphone API, speech recognition engine, audio upload tool, or background listener. It does not send messages to WhatsApp or Telegram.

When a transcript is present, rewrite that transcript. If audio is available to the model, use only intelligible content. Never imply access to unavailable audio. No third-party transcription uploads are part of this plugin.

Self-correction: “700, sorry 750” → 750. Uncertainty: “700 or 750” → keep both. Meaningful repetition may emphasize urgency. Remove stutters and obvious duplicate fragments only. Do not infer an unfamiliar person's name or repair an account number by guesswork. Preserve an unclear but noncritical phrase if possible; ask one focused question when a missing name, amount, date, negation, or recipient would materially alter the message.

“Tell Ahmed I will be late” → formulate an outgoing message to Ahmed (“I will be late”), when the intent is explicit; do not claim it was sent. Do not automatically drop third-person reporting when the user is actually describing a conversation. Greetings and closings mentioned as drafting instructions belong in the outgoing message; explanations about the dictation process do not.
