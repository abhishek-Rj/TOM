# Taste of Mom website

Landing page for tasteof.mom: traditional East Indian (mostly Bihar) homemade snacks made by rural women.
The visual design is approved and final. Build it faithfully. Do not redesign it.

@AGENTS.md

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
2. `design/source/homepage.dc.html`: exact values as inline styles
3. The `taste-of-mom-design` skill (`.claude/skills/taste-of-mom-design/SKILL.md`): rules and tokens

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
| SariSide / SariBand | 56px side strips / 48px and 24px bands |
| Nav | header (`data-state` top or floating): shrinks to a centred 1040px bar on first scroll, band |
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
- Don't invent phone or tablet layouts. They are not designed yet: ask first.
- Don't treat Sunita Devi, Kavita Kumari or Lakshmi Devi as real. They are placeholders (`lib/people.ts`).

## Commit messages
`<type>: <summary>` where type is `feat`, `fix`, `improvement`, `docs` or `chore`.
The body starts with `Type:` and lists what changed and why.

## Done means
- Matches the reference screenshot at 1440 wide
- Lighthouse accessibility 95 or higher
- `npm run build`, `npm run lint`, `npm run typecheck` all pass
