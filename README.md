# Road Watch

A personal web app that uses your phone's GPS to warn you about speed cameras ahead.

- Live map showing where you are and every camera segment (red lines)
- One short voice warning as you approach a camera segment ("Speed camera, 800 feet. Limit 35."), only when you are travelling on that street. Side streets, parallel streets and crossings stay silent. Turn onto a segment and you get "Speed camera zone. Limit 35."
- Camera data for Los Angeles (LADOT's public feed) and Glendale (bundled from the city's program map)
- Works offline once installed; your location never leaves your phone

## Use it

Open the GitHub Pages address in Safari on your iPhone, tap **Share → Add to Home Screen**, then open Road Watch and tap **Start**. Cameras load automatically.

## Files

| File | What it is |
|---|---|
| `index.html` | The whole app |
| `sw.js` | Offline support |
| `manifest.webmanifest`, `icon*` | Home-screen app name and icons |
| `leaflet.js`, `leaflet.css` | Map library ([Leaflet](https://leafletjs.com) 1.9.4, BSD-2-Clause) |
| `glendale.geojson` | Glendale's 9 camera corridors |
| `la.geojson` | Los Angeles camera segments, refreshed weekly from LADOT by `.github/workflows/update-cameras.yml` (`scripts/update_cameras.py`). Run it by hand from the repo's Actions tab. |

Map tiles © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors.
