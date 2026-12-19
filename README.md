# shorts-videos

Daily YouTube Shorts: short, all-ages visual horror stories (English, narrated slideshow format).

- `videos/` – every rendered video that has been published (file name = story slug).
- `tools/make_slides.py` – draws the slide images (edit the `slides` list for a new story).
- `tools/encode.sh` – turns slide images into one 1080x1920 mp4.

Videos are served from raw.githubusercontent.com so they can be fetched by the YouTube upload connector.
