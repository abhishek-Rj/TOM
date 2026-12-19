# Taste of Mom website

Landing page (desktop and phone) for tasteof.mom: traditional East Indian (mostly Bihar) homemade snacks made by rural women.
The visual design is approved and final. Build it faithfully. Do not redesign it.

`AGENTS.md` is a link to this file and `.agents/` is a link to `.claude/`, so every coding agent reads the
same rules and skills. Edit `CLAUDE.md` and `.claude/`. Agents without skill support should read
`.claude/skills/taste-of-mom-design/SKILL.md` before building.

## Stack
- Next.js 16 (App Router, `cacheComponents` on), TypeScript, React 19, npm
- CSS Modules plus `design/tokens.css` (imported once, in `app/globals.css`). No Tailwind, no UI kit.
- Fonts through `next/font/google` in `app/fonts.ts`: Young Serif (`--font-title`), Geist (`--font-body`),
  Kaushan Script (`--font-logo`, logo only)
- Text styles live in `components/Typography/Typography.module.css`. Use `composes:`; never repeat
  size, weight, line height or text colour in a component module. Text colours: ink, soft, red, paper.
- No `src/` directory. The repo root is the app.

## Commands
- `npm run dev` / `npm run build` / `npm start`
- `npm run lint` and `npm run typecheck`

## Source of truth, in order
1. `design/reference/homepage.png`: the approved page at 1440 wide (2x export)
2. `design/source/homepage.dc.html` (desktop) and `design/source/mobile/` (phone: top, scrolled, menu open):
   exact values as inline styles. `design/reference/mobile-*.png` are renders of the phone screens.
3. The `taste-of-mom-design` skill (`.claude/skills/taste-of-mom-design/SKILL.md`): rules and tokens

## Screen sizes
- Phone: below 768px, designed at 390. Media query `(max-width: 767.98px)`.
- Desktop: designed at 1440.
- 768 to 1439 is **not designed**. Ask before inventing a tablet layout.
- Phone designs exist for the header, hero, snack grid, story and best sellers. The impact, closing and
  footer phone layouts are our assumption, listed in `PROJECT_STATUS.md`, until they are approved.

## Status and next steps
Read `PROJECT_STATUS.md` before starting and update it when a step is done. `PROMPTS.md` has the
handoff's prompt for each step; where it disagrees with this file, this file wins.

## Folder structure
```
app/                     routes only: layout.tsx (frame), fonts.ts, page.tsx (section order), globals.css
components/<Name>/       one folder per component
  <Name>.tsx             the component, named export
  <Name>.module.css      its styles, if it has any
  index.ts               re-export: import { Name } from "@/components/Name"
lib/                     data and config (products, people, links), no UI
public/images/           runtime assets: products/ people/ snacks/ hero/
design/                  reference only: tokens, source HTML, SVGs, generators, screenshot
docs/                    handoff notes
```

## Components
| Component | Owns |
|---|---|
| Typography | every shared text style (CSS only) |
| SariPattern | the woven border SVG, shared by both borders |
| SariSide / SariBand | side strips (56px, phone 18px) / bands (48 and 24px, phone 26 and 18px) |
| Nav | desktop header (`data-state` top or floating): shrinks to a centred 1040px bar on first scroll |
| MobileNav | phone header (`data-state` top, floating or menu) with the menu sheet |
| Hero, HeroPrint, SnackRow | headline and buttons, background print, photo row |
| StorySection | warm section with the kitchen illustration |
| BestSellers, ProductRow | two column list / one product |
| ImpactSection, PersonCard | staggered portraits |
| ClosingCta | red closing block |
| Footer | band above the footer and the footer itself |
| PhotoCircle | round photo with the red ring |

## Do
- Match the reference to the pixel at 1440: sizes, spacing, copy.
- Keep each component's markup and styles inside its own folder.
- Copy numbers from `design/source/homepage.dc.html`. Use token variables for colour and fonts.
- Keep product data behind `getProducts()` and links in `lib/links.ts`.
- Use the supplied SVGs as they are.
- Give every image alt text (empty only for decoration) and keep keyboard focus visible.
- Commit each step with a detailed message.

## Don't
- Don't add Tailwind, a UI kit, or an icon pack.
- Don't add gradients, shadows, dark overlays, stock photos, icon rows, card grids or pill buttons.
- Don't add accent colours. Brand red is the only UI accent.
- Don't add copy, filler or sections. No em dashes in site copy.
- Don't import from `design/` at runtime (tokens.css is the one exception).
- Don't set a global `box-sizing: border-box`: the design's measurements assume the browser default.
- Don't invent tablet layouts, or change the desktop layout when working on phones.
- Don't treat Sunita Devi, Kavita Kumari or Lakshmi Devi as real. They are placeholders (`lib/people.ts`).

## Commit messages
`<type>: <summary>` where type is `feat`, `fix`, `improvement`, `docs` or `chore`.
The body starts with `Type:` and lists what changed and why.

## Done means
- Matches the reference at 1440 wide, and the phone screens at 390 wide with no horizontal scroll
- Lighthouse accessibility 95 or higher
- `npm run build`, `npm run lint`, `npm run typecheck` all pass

<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->

<!-- BEGIN:nextjs-agent-upgrade -->

## Next.js upgrade reminders

Upgrade reminders emitted by this project's installed Next.js CLI during `next dev` or `next build` are part of the `experimental.agentUpgrade` workflow. Follow these reminders' instructions while respecting user instructions declining upgrades.

<!-- END:nextjs-agent-upgrade -->
