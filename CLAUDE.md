# Salty Dogz Patent Co. website (saltydogzpatents.com)

The shop for vintage patent drawing prints. Plain web pages: **whatever is in `site/` is the
website**. Payment, print files and Printful orders are handled by the `salty-patents-checkout` robot
(live since Dec 24, 2026; Dave approves every order before Printful). The print art comes from the Salty Dogz Patent App.

## Dave's rules (always follow these)

1. **Dave is new to this. Do everything you can yourself and give Dave one step at a time.**
   Plain English, say exactly where to click, wait for his answer before the next step.
2. **Never publish the shop address. It is Dave's home.** "Morehead City, NC" is fine.
3. **Don't show the Etsy star rating anywhere.**
4. **Print pictures must use Dave's real title font (Trajan Pro).** Make website pictures in the
   Patent App on Dave's Mac, never with a stand-in font.
5. Ask Dave first before anything goes live, a price changes, or a customer is emailed.

## How it's built

| File | What it is |
|---|---|
| `site/index.html` | Home page. All products are in `const P=[...]` |
| `site/shop.html` | Same file; it shows the Shop all page when opened as /shop. Keep the two identical except the `canonical` line (each page's own address, for Google; `src/build.py` fills it in). Link to `/shop` and `/`, never `shop.html` or `index.html` |
| `site/img/s/<id>.webp` | Each print in 6 colors side by side (black, blue, green, red, purple, vintage) |
| `site/img/w/<n>.webp` | Brick-wall pictures, 12 prints per file. `p.w = [file, slot]` |
| `site/img/rooms/` | The 4 "On the wall" room pictures |
| `site/prints/<id>.html` | One page per print for Google and Pinterest, plus `site/prints/index.html` (every print). Made by `src/build_prints.py` |
| `site/img/one/<id>.jpg` | Each print in its lead color (made by `build_prints.py` from `img/s/`) |
| `site/sitemap.xml`, `site/robots.txt` | Made by `build_prints.py`. Rerun it whenever prints are added |
| `src/mock.js` | Finished-print preview (frames, hangers, metal). Same drawing as `MOCK` in the checkout robot: change both |
| `wrangler.jsonc` | Tells Cloudflare to publish `site/` |

Prices: $25 / $35 / $45 / $55 / $65 for 8x10 / 11x14 / 16x20 / 18x24 / 24x36 unframed. Frame, hanger and
metal add-ons are `FA`, `HA` and `FIN` in `src/page.html` and the top of the robot's `worker.js` (cents):
change both together. Shipping $5.95, free on orders of $35 or more. Wood hangers only on tall prints.

`src/page.html` is the shop. It is turned into `site/index.html` and `site/shop.html` with the print list
from `site_P.json` replacing `/*__P__*/`.

## How it goes live

Putting a change on `main` publishes it through Cloudflare (Workers Builds: salty-patents-site).
Test first (`python3 -m http.server 8124 --directory site`), show Dave, get a clear yes, then push.
If something breaks, `git revert` on `main` and push, and tell Dave.

After adding prints: rebuild the shop page, then run `python3 src/build_prints.py` so each new print gets its page and the sitemap is updated.

## Facebook tracking

Added Dec 28, 2026 (Dave said go). `site/px.js` holds the Meta pixel 1490586679929194, shared with the maps and Salty Pour
sites. Every page loads it, print pages included. It reports page views, AddToCart, InitiateCheckout and Purchase, only on
saltydogzpatents.com, never for robots, and it is off for Global Privacy Control. `/privacy` (made by `build_prints.py`) tells
shoppers about it: keep the two in step. No ads run for this store yet.

**Contact email:** dave@saltydogzmaps.com, at the bottom of every page and on `/privacy` (Dave said yes Dec 28, 2026). It can become a
hello@saltydogzpatents.com address later: change `src/page.html` and `src/build_prints.py`.

**Returns** (Dave approved the wording Dec 28, 2026): `/returns`, made by `build_prints.py`. Damaged or wrong prints are replaced free with a
photo by email within 21 days of delivery (Printful's own limit is 30); no other returns. Same policy as Salty Pour and Posters.

**Delivery wording** (Dave said yes Dec 28, 2026): "most orders arrive in 1 to 2 weeks", in the product window and on every print page. The order
email from the checkout robot says most orders ship in 3 to 5 business days, which fits.

**Shopping list** (Dave said yes, Dec 28, 2026): `site/feed.xml` lists every print for Google Shopping's free listings, Pinterest and Facebook. Made by `src/build_prints.py` with `src/feed.py`; opens at 8x10, $25, $5.95 shipping. The price, size and shipping there and in each print page's hidden product data must match what the page shows first, or Google turns the print down. The hidden data uses one `Offer`, never `AggregateOffer`: a price range is not allowed in Google's shopping listings. The footers link the Salty stores to each other.
