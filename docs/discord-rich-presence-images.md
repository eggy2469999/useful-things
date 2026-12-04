# Images for Discord Rich Presence

Large Image and Small Image accept an asset key or a direct URL.

## Direct URL
- It must point at the image file itself (ends in .png, .jpg or .gif) and open as only the image in a browser.
- GitHub: `https://raw.githubusercontent.com/USER/REPO/BRANCH/image.png` (the repo must be public).
- Imgur: `https://i.imgur.com/ID.png`.
- Avoid spaces and parentheses in file names.

## Asset key
1. Open the Discord Developer Portal and choose your application.
2. Go to Rich Presence, then Art Assets.
3. Upload a square image (1024x1024 recommended, 512x512 minimum) and name it.
4. Use that name as the key. The app must use the same application ID.

## Troubleshooting
- Blank image: the link is a web page, not the file, or the repo is private.
- GIFs may show as a still frame.
- New assets can take a few minutes to appear.
