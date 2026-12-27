# Design Decisions

## 1. Build my own features from the raw URL
**Choice:** I use only the raw URL column, not the dataset's ready-made features.

**Why:** The API receives only a URL and must never open it (SSRF risk).
Some ready-made features need the page content, so they would not be
available at prediction time.