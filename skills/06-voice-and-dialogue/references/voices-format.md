# voices.json Format

Keep one `voices.json` per series so every character sounds identical across episodes:

```json
{
  "series": "example-series",
  "defaultLanguage": "hi",
  "characters": {
    "Aarav": {
      "provider": "edge-tts",
      "voiceId": "hi-IN-MadhurNeural",
      "elevenLabsBackupId": "",
      "notes": "Calm baritone, warm adult courier tone"
    },
    "Narrator": {
      "provider": "edge-tts",
      "voiceId": "hi-IN-SwaraNeural",
      "elevenLabsBackupId": "",
      "notes": "Measured, mysterious evening storyteller"
    }
  }
}
```
