---
name: taste-of-mom-design
description: Design system and build rules for the Taste of Mom (tasteof.mom) website. Use when building or changing any page, component or illustration for this site so it matches the approved sari border design.
---

# Taste of Mom design

Taste of Mom sells traditional East Indian homemade snacks (mostly Bihar) made by rural women. The approved homepage direction is "sari border led": cream paper, a red woven sari border framing the page, hand inked illustrations, real product photos in circles. It should feel minimal, warm and nostalgic, never like a template.

Source files, if present in the project: `design/tokens.css`, `design/source/homepage.dc.html` (exact values), `design/svg/` (illustrations). Prefer them over redrawing.

## Colour
| Token | Hex | Use |
|---|---|---|
| paper | #FFFCF5 | page background |
| warm | #F6EEDD | alternate sections |
| ink | #201915 | headings and main text |
| soft | #52443A | secondary text |
| red | #A3261D | logo, sari border, primary button, links, thin rules, closing section |
| gold | #C79A2B | only inside the sari border pattern |
| rule | #E3D2C4 | hairlines between list items |
| print | #E3CBBB | hero background print outlines |
Indigo #26346B, leaf #4F7A3B, terracotta #B4502F and turmeric #E3A71F appear only inside illustrations. No dark green. No gradients, shadows or dark overlays.

## Type
- Titles: Young Serif, weight 400. Logo: Kaushan Script in red, nothing else uses it.
- Body and UI: Geist 400 to 700.
- Sizes at 1440 wide: hero h1 88/1.04, closing h2 72/1.05, impact h2 60/1.08, section h2 56/1.1, product name 30/1.15, person name 22, price 20 (Young Serif, red), hero sub 21/1.65, section paragraph 21/1.7, list text 17/1.55, links and buttons 16 to 17 weight 600, eyebrow 15 uppercase tracking .16em weight 600 red, snack label 15 uppercase tracking .12em weight 500.

## Page frame
- 1440 wide. A 56px red sari strip runs down both sides full height. Content width is 1328.
- Header 96px tall, three columns (1fr auto 1fr), padding 0 24: Home, About Us, Products left; logo centre at 46px; Membership, Contact and a 44px circular cart button right. Links 17px, gap 36.
- A 48px sari band sits under the header. 24px sari bands separate story from products and the closing section from the footer.
- Sari band pattern: red ground, two light lines (2px) and a gold hairline near top and bottom edges, a hollow diamond with a gold dot every 30px. Side strip is the same rotated. Use `design/svg/pattern/` or draw it as an SVG pattern.

## Sections in order
1. **Hero** on paper. A scattered hand drawn mithai print sits behind it (see Print). Centred column max 1100, padding 96 top and 104 bottom, gap 28. Eyebrow "Homemade in Bihar, Bengal and Odisha", h1 "Made at home in Bihar. Sent to yours.", sub, then a red button "See the snacks" (56 high, padding 0 34, paper text) and a text link "Know our story" (red, underlined, offset 6). Below, a row of six round product photos with labels, between two 1px red rules.
2. **Story** on warm, padding 120. Centred 760 column: eyebrow "Our kitchens", h2 "Made by hand, the way your grandmother would.", paragraph. Then a framed illustration (max 1000, 14px padding, 1px red border, paper fill, ratio 16:8) and a 19px caption.
3. **Best sellers** on paper, column 1100, padding 120 top 112 bottom. h2 "What our people love most" and a "See all snacks" link, then two columns (gap 72). Each row: 152px circular photo, name, one line of origin, price and "Add to cart" link, 1px rule above each row.
4. **Impact** on warm. h2 "Every packet pays the woman who made it." left, short paragraph right. Three framed 3:4 portraits (padding 10, 1px red border) staggered down by 0, 56 and 112px, each with name in Young Serif and one line.
5. **Closing** red ground, paper text. Thin 10px strip on top. h2 "Come and taste it.", paragraph (max 600), paper button with red text "Shop the snacks".
6. **Footer** padding 36 40: logo left in 30px, one line of text right.

## Navigation behaviour (desktop)
Two states on one element, `data-state="top | floating"`. This replaces the earlier compact and open plan.
- top: the 96px attached header with the 48px sari band under it.
- floating: as soon as the page scrolls (about 8px) the header morphs into a detached bar, centred, 16px from the top, 1040 by 80, square corners. Every link, the 32px logo and the cart stay visible.
The floating bar has a 16px frame drawn from the 24px sari band. Inside, paper at 80 percent with a 12px backdrop blur. No shadow. A 1px paper line outside the frame. Animate over 320ms ease out, respect prefers-reduced-motion.

## Mobile (390 wide, designed)
Phone is designed for the nav and the top of the homepage. Use the mobile layout below 768px wide. Between 768 and 1440 is not designed yet, so ask before inventing it.
- Side sari strips are 18px, not 56px. Content sits inside them with 16 to 20px padding.
- Header 64px: logo left (Kaushan Script 32px, red), three red lines on the right (24px wide, 2px thick, 5px gap, square ends) in a 48px tap target. A 26px sari band sits under it.
- Hero: eyebrow 12px, h1 Young Serif 44/1.06 centred, sub 17/1.6, full width red button 52px high, "Know our story" link, then a 3 by 2 grid of 88px round photos with 11px uppercase labels. The scattered print is behind it at 60 percent opacity and scale .8.
- Section headings 34/1.1. Product rows: 88px photo, then name Young Serif 22, origin 14/1.5, price 17 red, Add to cart 14 weight 600. Rows have a 1px rule above and 20px padding.
- Scrolled (from the first 8px of scroll, as on desktop): floating bar, top 10px, 296 by 56, centred, 8px sari frame, blurred paper panel, logo 26px and the three lines.
- Menu open: the same bar stretches to 342 wide and about 540 tall, still detached. The lines become a cross. Rows are Home, About Us, Products, Membership, Contact and Cart, all Young Serif 30/1.1 with 15px padding and a 1px rule between. The first five end in a red chevron, Cart ends in a red cart icon. Below them a red full width "See the snacks" button, 52px. Behind the panel, a veil of paper at 55 percent with a 5px blur (never dark). Tap outside, Escape or the cross closes it.

## Photos
Round, 1px red ring, 5px paper gap inside the ring, `object-fit: cover`, square crop. 124px in the hero row, 152px in lists. Use real product photos from the site API. Photos are the only photographic element.

## Illustrations
Hand inked look: dark brown outline (#3A2A20) around a flat colour wash that is offset about 1.7px so it looks slightly misregistered, a little hatching and speckles, and a slight wobble filter. Drawn: laddoo, jalebi, fafda, khaja, tilkut, rasgulla, thekua, anarsa, shakarpara, nimki, sattu, chai kulhad, marigold, and three women with sari, bindi and earrings. Reuse the supplied SVGs. When a new dish is needed, draw it in the same way and keep the palette. Do not use clip art, emoji or icon packs.

## Print (hero background)
Scattered, not a grid. About 70 dishes at scale .62 to .86 and rotation up to 28 degrees, spaced at least 150px apart, never the same dish next to itself, with small marigolds and hollow diamonds filling gaps. Every colour is mixed 76% toward paper so it reads as a very pale print. It is decorative: `aria-hidden`, sits behind text, never competes with the headline. Use `design/svg/pattern/hero-print.svg` sized 1328 by about 1000, centred.

## Copy
Plain, warm, human. Short sentences. No em dashes. Placeholders are in brackets until real names exist. The women named in the concept (Sunita Devi, Kavita Kumari, Lakshmi Devi) are made up and must be replaced with real, verified people before launch.

## Do not
Add card grids with shadows, icon rows, gradients, stock photos, AI looking photos, dark overlays, new accent colours, or rounded button pills. Buttons are square cornered. Links are red and underlined.

## Checklist before saying a page is done
Compare at 1440 wide with the reference. Check fonts loaded, sari strips run full height, no horizontal scroll, every image has alt text, keyboard focus is visible, text contrast is at least 4.5:1 (paper on red is fine, print behind text must stay faint).
