# Design Decisions

## 1. Build my own features from the raw URL
**Choice:** I use only the raw URL column, not the dataset's ready-made features.

**Why:** The API receives only a URL and must never open it (SSRF risk).
Some ready-made features need the page content, so they would not be
available at prediction time.

## 2. Count subdomains with tldextract, not by counting dots
**Choice:** I use tldextract with its bundled public suffix list to find the
subdomain, instead of counting dots in the host.

**Why:** Counting dots is wrong for suffixes with more than one part.
`example.co.uk` has two dots but no subdomain, while `www.example.com` has
two dots and one subdomain. tldextract knows which endings are suffixes.
I use the bundled list (`suffix_list_urls=()`) so it never downloads the
list from the internet: no network calls, and the same result every run.
