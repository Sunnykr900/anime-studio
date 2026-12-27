# project.json Schema Reference

Every episode keeps a single `project.json` tracking state, assets, costs, and status:

```json
{
  "title": "Episode Title",
  "series": "optional-series-slug",
  "episodeNumber": 1,
  "lengthSec": 60,
  "aspect": "16:9",
  "language": "Hindi",
  "audience": "general young adult",
  "assumptions": ["Defaulted to 60s, 16:9, Hindi"],
  "referenceBriefPath": null,
  "status": "brief",
  "spendApprovedCalls": [],
  "characters": [
    {
      "id": "char-01",
      "name": "Aarav",
      "sheetPath": "assets/char_aarav_sheet.png",
      "fixedDescription": "26-year-old South Asian man, lean build, warm brown skin...",
      "voiceId": "hi-IN-MadhurNeural",
      "paidBatch": false
    }
  ],
  "shots": [
    {
      "id": "shot-01",
      "beat": "hook",
      "durationSec": 4.0,
      "mediaType": "still",
      "cameraMove": "punch-in",
      "provider": "nano-banana-3",
      "paidImage": false,
      "assetPath": "assets/shot_01.png",
      "status": "planned"
    }
  ],
  "voiceLines": [],
  "sfxCues": [],
  "musicCues": []
}
```
