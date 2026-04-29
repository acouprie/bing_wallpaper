# bing-wallpaper

Downloads the Bing Picture of the Day and sets it as your desktop wallpaper on Linux (GNOME).

Based on [mammuth/bing-wallpaper](https://github.com/mammuth/bing-wallpaper).

## Scripts

- **`dl_bing_wallpaper.py`** — fetches today's Bing wallpaper from the French locale (`fr-FR`) and saves it to `~/Pictures/BingWallpaper/`. Skips the download if today's image is already present.
- **`set_bing_wallpaper.py`** — picks a random image from `~/Pictures/BingWallpaper/` and sets it as the GNOME desktop wallpaper (both light and dark variants) via `gsettings`.

## Usage

```bash
# Download today's wallpaper
python dl_bing_wallpaper.py

# Set a random downloaded wallpaper
python set_bing_wallpaper.py
```

## Automation

To run both scripts daily, add them to your crontab:

```
0 9 * * * python /path/to/dl_bing_wallpaper.py && python /path/to/set_bing_wallpaper.py
```

## Requirements

- Python 3
- GNOME desktop environment
- `~/Pictures/BingWallpaper/` directory must exist
