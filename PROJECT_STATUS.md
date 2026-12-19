# Taste of Mom redesign: project status

Last updated 19 December 2026. Brand: homemade East Indian (mostly Bihar) snacks made by rural women. Site: tasteof.mom.

## Decisions made
- Direction: sari border led. Cream paper, red woven sari border frame, hand inked illustrations, real product photos in circles.
- Fonts: Young Serif (titles), Geist (body), Kaushan Script (logo only).
- Stack: Next.js (App Router, TypeScript), CSS Modules, design tokens in design/tokens.css.
- Hero has a pale scattered print of mithai drawings (random placement, not a grid).
- Real product photos and prices come from the site API (api.tasteof.mom). The six featured snacks are Thekua, Anarsa, Shakarpara, Nimki, Makhana Dryfruit Laddoo and Chana Sattu.
- Women, names and places in the story and impact sections are made up for the concept. Replace with real, verified people before launch.

## Designed (on the canvas)
- [x] Desktop homepage, 1440 wide, all sections
- [x] Mobile navigation: top, scrolled floating bar, menu open (390 wide)
- [x] Mobile homepage top section (hero, snack grid) and scrolled content (story, best sellers)

## Not designed yet
- [ ] Impact section, closing section and footer on phones (built with the assumptions below, needs approval)
- [ ] Tablet widths (768 to 1440). At 768 the desktop header overlaps itself and at 1024 it is very tight
- [ ] Products page (desktop and mobile), same style, real catalogue and four categories: Festive Specials, Traditional Range, Unique Flavours, Health Uncompromised
- [ ] About Us, Membership, Contact, cart, product detail pages

## Built (real code)
- [x] Next.js project created
- [x] Fonts and tokens wired
- [x] Homepage desktop
- [x] Desktop floating header (top and floating states)
- [x] Mobile layout and mobile nav (below 768px)
- [ ] Real data from the API (it answers anonymous requests with 403)
- [ ] Products page
- [x] Accessibility and Lighthouse pass (100 desktop and mobile)
- [x] Deploy (https://tasteofmom.vercel.app, auto deploys from main)

## Phone assumptions to check
- Impact: one column, heading 34px, portraits stacked and centred at up to 280px wide, no stagger.
- Closing: heading 44px, text 16px, full width paper button.
- Footer: logo above the line of text, both centred.
- Story: the "Our kitchens" eyebrow and the caption are kept, though the phone screen does not show them.
- Best sellers: all six rows in one column (the screen shows three).
- The header floats from the first scroll, like desktop.

## Known gaps and cautions
- Photos in design/ and public/images/products are 220px copies. Use full size images from the API in the real app.
- The shakarpara photo has a black background and the sattu photo is a dark pack. Consider swapping for other site photos.
- The scatter in the hero print is one fixed layout (seed 11). In code, generate it once at build time or use the supplied svg.
- Fafda in the hero print is Gujarati. It was kept at the owner request.
