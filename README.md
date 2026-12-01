# Road Watch

A personal web app that uses your phone's GPS to warn you about speed cameras ahead.

- Live map showing where you are and every camera segment (red lines)
- Voice warning about 300 m before you reach a camera segment, but only when you're driving along that road, not across it
- Camera data for Los Angeles (LADOT's public feed) and Glendale (bundled from the city's program map)
- Works offline once installed; your location never leaves your phone

## Use it

Open the GitHub Pages address in Safari on your iPhone, tap **Share → Add to Home Screen**, then open Road Watch, load the cameras and tap **Start**.

## Files

| File | What it is |
|---|---|
| `index.html` | The whole app |
| `sw.js` | Offline support |
| `manifest.webmanifest`, `icon*` | Home-screen app name and icons |
| `leaflet.js`, `leaflet.css` | Map library ([Leaflet](https://leafletjs.com) 1.9.4, BSD-2-Clause) |
| `glendale.geojson` | Glendale's 9 camera corridors |

Map tiles © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors.
