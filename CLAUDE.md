# Salty Dogz Patent Co. website (saltydogzpatents.com)

The shop for vintage patent drawing prints. Plain web pages: **whatever is in `site/` is the
website**. Payment and Printful orders will be handled by `salty-checkout-robot`
(see the patent checkout plan there). The print art comes from the Salty Dogz Patent App.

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
| `site/shop.html` | Same file; it shows the Shop all page when opened as shop.html. Keep the two identical |
| `site/img/s/<id>.webp` | Each print in 6 colors side by side (black, blue, green, red, purple, vintage) |
| `site/img/w/<n>.webp` | Brick-wall pictures, 12 prints per file. `p.w = [file, slot]` |
| `site/img/rooms/` | The 4 "On the wall" room pictures |
| `wrangler.jsonc` | Tells Cloudflare to publish `site/` |

Prices: $25 / $35 / $45 / $55 / $65 for 8x10 / 11x14 / 16x20 / 18x24 / 24x36, free US shipping.
The cart is not connected to checkout yet; it shows an "opens very soon" note.

## How it goes live

Putting a change on `main` publishes it through Cloudflare (Workers Builds: salty-patents-site).
Test first (`python3 -m http.server 8124 --directory site`), show Dave, get a clear yes, then push.
If something breaks, `git revert` on `main` and push, and tell Dave.
