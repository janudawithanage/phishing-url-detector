# Design Decisions

## 1. Build my own features from the raw URL
**Choice:** I use only the raw URL column, not the dataset's ready-made features.

**Why:** The API receives only a URL and must never open it (SSRF risk).
Some ready-made features need the page content, so they would not be
available at prediction time.

## 2. Use tldextract to find subdomains
**Choice:** I use tldextract with its bundled suffix list, not a split on dots.

**Why:** Suffixes like .co.uk have two parts, so counting dots gives wrong
results. The bundled list also avoids network calls.

## 3. Split by registered domain
**Choice:** I use GroupShuffleSplit, grouped by registered domain.

**Why:** With a random split, URLs from one domain could be in both train
and test. The model could memorise the domain and get unrealistic scores.