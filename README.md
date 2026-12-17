# Sara's catch game

A mobile browser game for Sara's Wholesome Food, Chicken & Brown Rice. Players slide the pack to catch the top 10 ingredients. Catching all ten reveals a 25% off coupon. Catching three nasties ends the round.

Play it: https://reachjasminebanga-tech.github.io/saras-catch-game/

Status: prototype. Plain HTML, CSS and JavaScript with no libraries.

## Files

| File | What it is |
|---|---|
| `index.html` | The built game, with fonts, images and code in one file. Don't edit it by hand. |
| `src/game.html` | Layout, styles and game code. Edit this one. |
| `src/sprites.svg` | The 10 ingredient and 7 nasty illustrations. |
| `src/pack.webp` | The pack image. |
| `src/*.woff2` | Londrina Solid and Barlow Semi Condensed, both from Google Fonts. |
| `src/build.py` | Combines everything in `src` into `index.html`. |

After an edit, run `python3 src/build.py`, then open `index.html`.

## What to change where

All of these are in the script in `src/game.html`.

- Coupon code, shop link and number of lives: `CONFIG`
- Ingredients, in pack order: `GOOD`
- Nasties: `BAD`
- Difficulty, in `tick()` and `spawn()`: `speed` is how fast items fall, `wait` is the gap between them, and `.54` is the share of good ingredients

## Before launch

- [ ] Replace the placeholder code `SARAS25`. It is in the page source, so anyone can find it without playing. For a real launch, have the server issue a unique, single-use code for each winner. The win is decided in the browser, so limit codes per customer on the server too.
- [ ] Restrict the discount to Sara's products in Shopify.
- [ ] Have the product team confirm that no item in `BAD` is in the recipe. The game says "Not in Sara's" for each one.
- [ ] Replace `pack.webp` with clean artwork. The current image has a thin red print line at the bottom left.
- [ ] Test on real iPhones and Android phones, including sound and vibration. So far it has only been tested in a desktop browser at phone sizes.
- [ ] Add analytics if needed: plays, wins, code copies and shop clicks. There are none now.
