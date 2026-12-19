# Prompts, in order

Always start a new Claude Code session with: "Read CLAUDE.md, PROJECT_STATUS.md and load the taste-of-mom-design skill."

## 1. Create the project
```
Set up a Next.js project in this folder with TypeScript, App Router, ESLint, no Tailwind, src directory off. Install nothing else. Import design/tokens.css in app/globals.css. Create app/fonts.ts with next/font/google: Young Serif 400 (variable --font-title), Geist 400 500 600 700 (variable --font-body), Kaushan Script 400 (variable --font-logo). Apply the variables on html in app/layout.tsx. Remove the font lines from tokens.css so the names do not clash. Run next build.
```

## 2. Page frame and shared parts
```
Build the page frame in app/layout.tsx: 56px red sari side strips on both sides, full height, content width 1328. Create components SariBand and SariSide from design/svg/pattern. Create the Footer. Compare with design/source/homepage.dc.html. Run next build.
```

## 3. Desktop homepage, one section at a time
```
Build the Hero section from design/source/homepage.dc.html, including the scattered print (design/svg/pattern/hero-print.svg as an aria-hidden background) and the six round photo row. Use public/images/products for now. Render at 1440 wide and compare with design/reference/homepage.png. Fix every difference in size, weight or spacing before moving on.
```
Repeat with: Story section, Best sellers, Impact section with the three portraits, Closing section. Then:
```
Review the whole page against the reference at 1440 wide. List any difference and fix it.
```

## 4. Desktop navigation
```
Build components/Nav.tsx with three states (top, compact, open) exactly as described in the skill section "Navigation behaviour (desktop)". Use an IntersectionObserver on a sentinel at the bottom of the hero. Frame uses design/svg/pattern/nav-frame-compact-296x56.svg as the visual reference but must scale to the bar size, so build it with an SVG pattern or CSS. Test hover, keyboard focus, Escape, reduced motion, and the red closing section.
```

## 5. Mobile (below 768px)
```
Make the homepage responsive below 768px using the skill section "Mobile (390 wide, designed)" and the files in design/source/mobile. Start with the header and the three nav states (top, scrolled floating bar, menu open). Tap on the three lines opens the menu, tap outside or Escape closes it, focus is trapped inside the open menu and returns to the button on close. Then the hero, snack grid, story and best sellers. The impact section, closing section and footer are not designed for mobile yet: build a sensible stacked version, keep the same fonts and colours, and list what you assumed so I can check it.
```

## 6. Real data
```
Replace the hardcoded six snacks with data from the product API at https://api.tasteof.mom (inspect the network calls on https://tasteof.mom/products to find the endpoint). Keep the hardcoded list as a fallback. Use next/image with remotePatterns for api.tasteof.mom, and show full size photos cropped to circles. Add a typed fetch function and handle loading and errors.
```

## 7. Products page (design first)
Ask Claude in the design chat to design the Products page in this style, desktop and mobile. Then:
```
Build app/products/page.tsx from the approved design. Use the real catalogue and the four categories. Reuse ProductRow and PhotoCircle.
```

## 8. Finish
```
Run next build, fix all type and lint errors, run Lighthouse on the homepage at desktop and mobile. Target 95 or higher for accessibility. Check every image has alt text and all interactive elements are reachable by keyboard. Update PROJECT_STATUS.md.
```
