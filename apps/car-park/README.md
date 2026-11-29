# Car Park

A one-page phone web app. Tap the big **P** when you park and it:

1. reads your GPS position,
2. builds a message with a Google Maps link, the **latitude (enlem)** and **longitude (boylam)**, accuracy, time and an optional note (e.g. "Level -2, bay B14"),
3. opens WhatsApp with that message addressed to your own number. Tap **Send** in WhatsApp.

It also keeps the last spot on the phone. Later, **Walk back to car** opens Google Maps walking directions to it.

Example message:

```
🚗 My car is parked here

Google Maps: https://www.google.com/maps?q=41.008238,28.978359
Enlem (Latitude): 41.008238
Boylam (Longitude): 28.978359
Accuracy: ±8 m
Time: Sun, Nov 29, 05:39 PM
Note: Level -2, bay B14
```

## Put it on your phone

Browsers only share location with pages served over **https**, so host the folder somewhere with https:

- **GitHub Pages:** repo Settings → Pages → deploy from branch, folder `/` → open `https://<user>.github.io/<repo>/apps/car-park/`.
  (Pages on a private repo needs a paid GitHub plan.)
- **Netlify Drop:** drag the `apps/car-park` folder onto https://app.netlify.com/drop.

Then open the link on your phone and choose **Add to Home Screen**, so it opens like an app.

Your WhatsApp number is never written into the code. Put it after `#` in the link, with the country code and no `+` or spaces:

```
https://<host>/apps/car-park/#905xxxxxxxxx
```

Open that personal link once (and use it for Add to Home Screen). The app remembers the number on that phone and always sends to it. Allow location when the browser asks.

## Files

| File | Purpose |
|---|---|
| `index.html` | The whole app (HTML, CSS, JS) |
| `icon.svg`, `apple-touch-icon.png` | Browser and home-screen icons |
