# Taste of Mom, landing page redesign

A redesign of the [tasteof.mom](https://tasteof.mom) landing page in a "sari border led" direction:
cream paper, a woven red border framing the page, hand inked illustrations and real product photos in circles.

## Run it
```bash
npm install
npm run dev        # http://localhost:3000
```
`npm run build && npm start` serves the production build. `npm run lint` and `npm run typecheck` check the code.

## Deploy
Hosted on Vercel (`vercel.json`). Sign in once with `vercel login`, then `vercel` for a preview
or `vercel --prod` for the live site.

## Built with
Next.js 16 (App Router), React 19, TypeScript and CSS Modules. No CSS framework.

## Layout of the repo
| Path | What is there |
|---|---|
| `app/` | layout, homepage, global styles |
| `components/` | one folder per component |
| `lib/` | product data, placeholder people, links |
| `public/images/` | photos and illustrations |
| `design/` | approved design: reference screenshot, source HTML, tokens, SVGs, generators |

Working rules are in `CLAUDE.md`.

## Current limits
- Designed for desktop (1440) and phone (390, used below 768px). Tablet widths are not designed yet.
- The phone layouts for the impact, closing and footer sections are provisional.
- Product data is a local copy. The live product API refuses anonymous requests (403), so `lib/products` returns the list from the design.
- Cart, product, about, membership and contact links go to the current tasteof.mom pages.
- The three women, their names and places are placeholder content and must be replaced with verified people before launch.
