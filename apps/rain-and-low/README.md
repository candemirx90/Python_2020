# Rain & Low

A small web app that shows the **rain chance** and **lowest temperature** for
yesterday, today and tomorrow at your location. It is the web version of the
"Rain & Low" Scriptable widget and uses the same data and colours.

- Weather: [Open-Meteo](https://open-meteo.com/) (free, no API key)
- Place names for your location: BigDataCloud's free reverse-geocoding endpoint
- City search: Open-Meteo geocoding

## Run it

It is plain HTML with no build step. Serve the folder over HTTP:

```bash
cd apps/rain-and-low
python3 -m http.server 8000
# open http://localhost:8000
```

Browsers only share your location with `https://` pages or `localhost`, so
host it on HTTPS (GitHub Pages, Netlify, Cloudflare Pages…) to use it on a phone.
On an iPhone, open it in Safari, then **Share → Add to Home Screen** to get an
app icon; the app shell then works offline and shows the last forecast.

## Using it

| Want to… | Do this |
|---|---|
| Use your location | Allow location when asked (default) |
| Pick another city | Tap the place name, search, pick a result |
| Go back to your location | Tap the place name → **Use my location** |
| Pin a place with a link | `?lat=39.93&lon=32.86` (optionally `&name=Ankara`) |
| Switch language | **TR / EN** button, or `?lang=tr` |

Below the cards, a line chart shows the **highest and lowest temperature for
six days**: the day before yesterday, yesterday, today and the next three days.
Orange is the high, teal the low, and the shaded band between them is the
day's range. The solid part is past days, the dashed part is the forecast, and
a dotted line marks 0°. Every point shows its temperature; tap or hover on a day to see both values together.

Rain colours: **likely** at 50% or more, **possible** at 20–49%, **unlikely**
below 20%. The rain chance is the day's highest hourly probability, the same
figure the widget shows.

If location is unavailable it falls back to your last place, then İstanbul.
The forecast refreshes every 30 minutes and whenever you return to the tab;
when the network fails it shows the last saved forecast marked **Offline**.
