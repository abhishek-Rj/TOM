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
- [ ] Desktop nav states (top, compact, open), plan is written in the skill
- [ ] Rest of the mobile homepage (impact section with portraits, closing section, footer)
- [ ] Tablet widths (768 to 1440)
- [ ] Products page (desktop and mobile), same style, real catalogue and four categories: Festive Specials, Traditional Range, Unique Flavours, Health Uncompromised
- [ ] About Us, Membership, Contact, cart, product detail pages

## Built (real code)
- [ ] Next.js project created
- [ ] Fonts and tokens wired
- [ ] Homepage desktop
- [ ] Desktop nav with scroll states
- [ ] Mobile layout and mobile nav
- [ ] Real data from the API
- [ ] Products page
- [ ] Accessibility and Lighthouse pass
- [ ] Deploy

## Known gaps and cautions
- Photos in design/ and public/images/products are 220px copies. Use full size images from the API in the real app.
- The shakarpara photo has a black background and the sattu photo is a dark pack. Consider swapping for other site photos.
- The scatter in the hero print is one fixed layout (seed 11). In code, generate it once at build time or use the supplied svg.
- Fafda in the hero print is Gujarati. It was kept at the owner request.
