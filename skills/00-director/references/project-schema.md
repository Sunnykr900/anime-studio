# project.json Schema Reference

Every episode keeps a single `project.json` tracking state, assets, costs, and status:

```json
{
  "title": "Episode Title",
  "series": "optional-series-slug",
  "episodeNumber": 1,
  "lengthSec": null,
  "lengthNote": "Always set to the exact duration chosen by the user (seconds or minutes -> seconds).",
  "aspect": "16:9",
  "language": "Hindi",
  "audience": "general young adult",
  "assumptions": [],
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
      "cameraAngle": "low-angle",
      "focalPoint": { "x": 50, "y": 38 },
      "cameraMove": "punch-in",
      "cinemaBars": true,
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
