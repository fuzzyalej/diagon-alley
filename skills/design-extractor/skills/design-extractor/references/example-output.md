# Design System Inspiration of Helios

## 1. Visual Theme & Atmosphere

Helios is built on absolute darkness — a near-black canvas (`#0a0b0d`) that reads not as a theme toggle applied to a light design, but as darkness-as-medium. The site belongs to a breed of developer-product aesthetics where constraint is the message: dark backgrounds signal focus, precision, and zero distraction. Nothing is decorative. The palette is almost entirely achromatic, with one blazing exception: an amber-gold accent (`#f5a623`) that functions as a singular, high-contrast signal for every action worth taking. There is no secondary brand color. The restraint makes the amber feel earned — it earns attention every time it appears.

The typography is anchored by Plus Jakarta Sans, a geometric variable font, applied with OpenType features `"ss01"` (alternate single-story *a*) and `"cv03"` (alternate *g*) globally — not as decoration, but as identity. At display scale (up to 64px), the font runs at weight 700 with tight -1.5px letter-spacing, creating compressed, engineered headlines. The weight system tops out at 700 and uses just four rungs: 400 (read), 500 (interact), 600 (announce), 700 (command). JetBrains Mono serves as the companion for code contexts, reinforcing the developer-tooling positioning with a monospace face that itself signals craftsmanship.

Elevation is communicated through background luminance stepping rather than dramatic shadows. The surface system moves in deliberate steps — `#0a0b0d` → `#111318` → `#1a1d24` → `#222630` — each 7–8 lightness units apart. Cards float above the page canvas through background color alone; shadows reinforce depth without producing it. The exception is the accent glow: `0 0 24px rgba(245, 166, 35, 0.18)`, a soft amber bloom that appears on primary CTAs and highlighted cards. It's the only warm shadow in the system — intentionally alien against the cool dark background.

**Key Characteristics:**
- Dark-first: `#0a0b0d` base canvas — not near-black, *actual* black with a subtle blue-cool undertone
- Plus Jakarta Sans with `"ss01", "cv03"` OpenType features — transforms a neutral geometric face into Helios's own
- Four-weight system: 400 / 500 / 600 / 700 — nothing below, nothing above
- Single accent color: amber-gold `#f5a623` — the only chromatic color in the UI chrome
- Amber glow shadow `rgba(245, 166, 35, 0.18)` on CTAs and featured cards — the signature depth effect
- Frosted glass navigation: `rgba(10, 11, 13, 0.80)` + `backdrop-filter: blur(12px)` — sticky header dissolves into content
- Semi-transparent white borders throughout: `rgba(255,255,255,0.06)` to `rgba(255,255,255,0.18)` — structure without noise
- Gradient text on hero: amber→yellow→amber linear gradient as the single decorative flourish


## 2. Color Palette & Roles

### Background Surfaces
- **Base Canvas** (`#0a0b0d`, `--color-bg-base`): The deepest layer. Homepage, section fills, page chrome. A near-pure black with an imperceptible blue-cool tint.
- **Surface** (`#111318`, `--color-bg-surface`): Cards, panels, the hero code block. First level above the canvas.
- **Elevated** (`#1a1d24`, `--color-bg-elevated`): Hover states on ghost buttons, secondary raised elements.
- **Overlay** (`#222630`, `--color-bg-overlay`): Dropdowns, popovers, modals — the highest surface in the stack.
- **Nav Frosted** (`rgba(10, 11, 13, 0.80)`): Sticky nav background — semi-transparent to reveal scrolled content.

### Text & Content
- **Primary Text** (`#f0f2f5`, `--color-text-primary`): Near-white with a cool-neutral cast. Headlines, card titles, nav logo. Not pure `#ffffff` — the subtle off-white reduces eye strain on dark backgrounds.
- **Secondary Text** (`#9aa3b2`, `--color-text-secondary`): Cool blue-gray. Body copy, hero subtitle, nav links.
- **Muted Text** (`#5c6473`, `--color-text-muted`): Placeholder, stat labels, footer copy. Two steps below secondary.
- **Disabled Text** (`#3a404d`, `--color-text-disabled`): Input placeholders, truly inactive elements.

### Brand & Accent
- **Amber** (`#f5a623`, `--color-accent`): The entire brand in one color. Primary CTA background, badge tint, section eyebrow labels. High contrast against dark backgrounds (approximately 7:1 on `#0a0b0d`).
- **Amber Hover** (`#fbb84a`, `--color-accent-hover`): Lighter, more saturated variant for hover states on amber elements.
- **Amber Dim** (`rgba(245, 166, 35, 0.12)`, `--color-accent-dim`): 12% amber tint for badge backgrounds and focus rings.
- **Amber Border** (`rgba(245, 166, 35, 0.30)`, `--color-accent-border`): 30% amber for badge/card borders and highlight card outlines.

### Border & Divider
- **Border Subtle** (`rgba(255,255,255,0.06)`, `--color-border-subtle`): Default card/section borders. Almost invisible — structure without weight.
- **Border Default** (`rgba(255,255,255,0.10)`, `--color-border-default`): Input fields, hero code block, hovered elements.
- **Border Strong** (`rgba(255,255,255,0.18)`, `--color-border-strong`): Hover states, active elements.

### Status Colors
- **Success** (`#22c55e`, `--color-success`): Green for positive states. Background: `rgba(34, 197, 94, 0.10)`.
- **Error** (`#ef4444`, `--color-error`): Red for destructive/error states. Background: `rgba(239, 68, 68, 0.10)`.
- **Warning** (`#f59e0b`, `--color-warning`): Amber-orange for warnings. Uses a slightly redder amber than the brand accent to distinguish.

### Shadow Colors
- **Shadow Dark** (`rgba(0,0,0,0.40)` to `rgba(0,0,0,0.60)`): Pure dark shadows for layers sm/md/lg.
- **Accent Glow** (`rgba(245,166,35,0.18)`, `--shadow-accent-glow`): Amber diffusion on primary CTAs and highlight cards — the brand's signature depth effect.
- **Focus Ring** (`rgba(245,166,35,0.12)`, 3px spread): Input focus state — matches amber dim.


## 3. Typography Rules

### Font Family
- **Primary**: `'Plus Jakarta Sans'`, fallback: `system-ui, -apple-system, sans-serif`
- **Monospace**: `'JetBrains Mono'`, fallback: `'Fira Code', ui-monospace, monospace`
- **OpenType Features** (body/global): `"ss01", "cv03"` — ss01 gives a single-story *a* (more geometric); cv03 modifies the *g* for a cleaner, rounder form. Applied globally via `font-feature-settings` on `body`.

### Hierarchy

| Role | Font | Size | Weight | Line Height | Letter Spacing | Notes |
|---|---|---|---|---|---|---|
| Display XL | Plus Jakarta Sans | clamp(40–64px) | 700 | 1.05 | -1.5px | Hero headline. Clamps responsively. |
| Heading XL | Plus Jakarta Sans | clamp(28–40px) | 600 | 1.15 | -0.8px | Section headlines |
| Card Title | Plus Jakarta Sans | 18px | 600 | 1.4 | -0.2px | Feature card headings |
| Body Large | Plus Jakarta Sans | 18px | 400 | 1.65 | normal | Hero subtitle, intro text |
| Body | Plus Jakarta Sans | 16px | 400 | 1.65 | normal | Card descriptions, general copy |
| Section Label | Plus Jakarta Sans | 11px | 600 | — | 0.12em | ALL CAPS eyebrow labels, amber-colored |
| Stat Number | Plus Jakarta Sans | 40px | 700 | 1.0 | -1.5px | Large metric display |
| Stat Label | Plus Jakarta Sans | 14px | 400 | 1.5 | normal | Stat description, muted |
| Nav Link | Plus Jakarta Sans | 14px | 500 | — | normal | Horizontal nav items |
| Nav Logo | Plus Jakarta Sans | 18px | 700 | — | -0.5px | Brand logotype |
| Button | Plus Jakarta Sans | 14px (sm), 15px (lg) | 600 | 1 | -0.1px | All button variants |
| Badge | Plus Jakarta Sans | 12px | 500 | — | 0.01em | Pill badges |
| Code Label | JetBrains Mono | 10px | 500 | — | 0.1em | ALL CAPS mono labels |
| Code Body | JetBrains Mono | 14px | 400 | 1.5 | normal | Code blocks, CLI examples |
| Footer Text | Plus Jakarta Sans | 13px | 400 | — | normal | Footer copy and links |

### Principles
- **700 is the peak** — reserved for hero displays, the logo, and stat numbers. It's the "shout" weight.
- **600 is the workhorse** — card titles, section headlines, buttons. Most emphasis is here.
- **Negative letter-spacing scales with size**: -1.5px at 64px display, -0.8px at 40px heading, -0.2px at 18px card titles, normal below 16px.
- **OpenType features are non-negotiable** — `"ss01", "cv03"` is what distinguishes Plus Jakarta Sans from a generic sans. Without them, the letterforms lose their geometric character.
- **Mono font for code contexts only** — JetBrains Mono appears only in `<code>`, `<pre>`, and technical labels. Never for UI chrome.
- **Secondary text color** (`#9aa3b2`) as the default for descriptive/body copy — primary text (`#f0f2f5`) is reserved for titles and key labels.


## 4. Component Stylings

### Buttons

**Primary (`btn-primary`)**
- Background: `#f5a623` (amber)
- Text: `#0a0b0d` (dark — reversed for legibility on amber)
- Border: `1px solid #f5a623`
- Padding: `9px 18px` (sm), `13px 28px` (lg)
- Radius: `8px` (sm), `12px` (lg)
- Hover: background `#fbb84a`, shadow `0 0 24px rgba(245,166,35,0.18)`
- Font: 14/15px, weight 600, letter-spacing -0.1px

**Ghost (`btn-ghost`)**
- Background: `transparent`
- Text: `#9aa3b2`
- Border: `1px solid transparent`
- Hover: background `#1a1d24`, text `#f0f2f5`, border `rgba(255,255,255,0.06)`

**Outline (`btn-outline`)**
- Background: `transparent`
- Text: `#f0f2f5`
- Border: `1px solid rgba(255,255,255,0.10)`
- Hover: border `rgba(255,255,255,0.18)`, background `#1a1d24`

### Cards

**Default Card**
- Background: `#111318`
- Border: `1px solid rgba(255,255,255,0.06)`
- Radius: `16px`
- Padding: `28px 32px`
- Shadow: `0 1px 3px rgba(0,0,0,0.40)`
- Hover: border `rgba(255,255,255,0.10)`, shadow `0 4px 16px rgba(0,0,0,0.50), 0 1px 3px rgba(0,0,0,0.30)`
- Transition: `border-color 0.15s ease, box-shadow 0.15s ease`

**Highlighted Card (`card-highlight`)**
- Background: `linear-gradient(135deg, #111318 0%, #14161e 100%)`
- Border: `1px solid rgba(245,166,35,0.30)` (amber border)
- Shadow: `0 1px 3px rgba(0,0,0,0.40), 0 0 24px rgba(245,166,35,0.18)` (amber glow)
- Use: Featured/promoted card in a grid

### Navigation

- Background: `rgba(10,11,13,0.80)` with `backdrop-filter: blur(12px)`
- Height: `64px`
- Border-bottom: `1px solid rgba(255,255,255,0.06)`
- Position: `sticky top:0`, `z-index: 100`
- Logo: 18px, weight 700, letter-spacing -0.5px, `#f0f2f5`
- Nav links: 14px, weight 500, `#9aa3b2` → hover `#f0f2f5` + `#1a1d24` bg, radius 4px
- Max-width container: `1200px`, padding `0 32px`

### Badges / Pills

**Standard Badge**
- Background: `rgba(245,166,35,0.12)`
- Text: `#f5a623`
- Border: `1px solid rgba(245,166,35,0.30)`
- Radius: `9999px` (pill)
- Padding: `4px 12px`
- Font: 12px, weight 500, letter-spacing 0.01em

### Input Fields

- Background: `#111318`
- Border: `1px solid rgba(255,255,255,0.10)`
- Radius: `8px`
- Padding: `10px 14px`
- Font: 14px, Plus Jakarta Sans, `#f0f2f5`
- Placeholder: `#3a404d`
- Focus: border `rgba(245,166,35,0.30)`, shadow `0 0 0 3px rgba(245,166,35,0.12)`

### Hero Code Block

- Background: `#111318`
- Border: `1px solid rgba(255,255,255,0.10)`
- Radius: `12px`
- Padding: `20px 28px`
- Shadow: `0 4px 16px rgba(0,0,0,0.50)`
- Label: JetBrains Mono, 10px, weight 500, 0.1em tracking, ALL CAPS, `#5c6473`
- Code line: JetBrains Mono, 14px, weight 400, `#f0f2f5`


## 5. Layout Principles

- **Max content width**: `1200px`, centered, `margin: 0 auto`
- **Page padding**: `0 32px` (desktop), `0 24px` (mobile ≤768px)
- **Base spacing unit**: 8px grid
- **Section vertical padding**: `96–120px` (desktop), `64–80px` (tablet)
- **Feature grid**: 2-column CSS Grid with `16px` gap → collapses to 1-column at ≤768px
- **Navigation height**: `64px` fixed
- **Hero padding**: `120px 32px 96px` — generous vertical breathing room
- **Stats row**: flexbox with `64px` gap between items, `1px` divider lines between
- **Card padding**: `28px 32px` — comfortable without feeling spacious
- **Button gap (hero actions)**: `12px` between buttons


## 6. Depth & Elevation

| Level | Usage | CSS Value |
|---|---|---|
| Flat (0) | Page canvas, transparent elements | no shadow |
| Surface (1) | Cards, panels, code blocks | `0 1px 3px rgba(0,0,0,0.40)` (`--shadow-sm`) |
| Raised (2) | Hover state on cards, dropdowns | `0 4px 16px rgba(0,0,0,0.50), 0 1px 3px rgba(0,0,0,0.30)` (`--shadow-md`) |
| High (3) | Modals, dialogs | `0 8px 32px rgba(0,0,0,0.60), 0 2px 8px rgba(0,0,0,0.40)` (`--shadow-lg`) |
| Accent Glow | Primary CTA hover, highlight card | `0 0 24px rgba(245,166,35,0.18)` (`--shadow-accent-glow`) |
| Focus Ring | Input focus state | `0 0 0 3px rgba(245,166,35,0.12)` |

**Elevation Philosophy**: Primary depth comes from background luminance stepping — `#0a0b0d` → `#111318` → `#1a1d24` → `#222630`. Each step is visually distinct even without shadows. Shadows reinforce the depth signal but don't create it. The accent glow is the single exception: it's a brand-flavored aura used sparingly to identify the most important interactive element on the page. Traditional dark-on-dark shadows are avoided; all shadow values use pure black rgba.


## 7. Do's and Don'ts

### Do
- Use `#0a0b0d` as the base canvas — not `#000000` (too harsh) or `#0d0d0d` (too warm)
- Always set `font-feature-settings: "ss01", "cv03"` on all Plus Jakarta Sans text — it's Helios's typeface, not generic Jakarta
- Apply negative letter-spacing at display sizes: -1.5px at 64px, -0.8px at 40px, -0.2px at 18px
- Use amber (`#f5a623`) only for CTAs, badges, and section labels — its power comes from scarcity
- Use `rgba(255,255,255,0.06)` as default border — solid dark colors look incorrect on dark surfaces
- Reverse button text to dark (`#0a0b0d`) on amber backgrounds — standard light text fails contrast
- Add the amber glow (`0 0 24px rgba(245,166,35,0.18)`) to primary CTAs on hover — it's the brand's signature interaction
- Use `backdrop-filter: blur(12px)` on sticky nav — the frosted glass effect ties nav to the dark aesthetic

### Don't
- Don't use pure `#ffffff` as text — `#f0f2f5` is the primary text; pure white looks jarring
- Don't add a second accent color — the entire system is amber + grayscale; introducing blue/green/red breaks the identity
- Don't use solid visible borders on cards (`border: 1px solid #333`) — use `rgba(255,255,255,0.06)` so borders fade into the dark surface
- Don't set font-weight above 700 — there is no 800/900 in this system
- Don't use warm-tinted black backgrounds — `#0a0b0d` has a cool undertone; warm blacks `#0d0b08` would clash with the amber accent
- Don't skip the focus ring on inputs — `0 0 0 3px rgba(245,166,35,0.12)` is the amber focus system
- Don't use JetBrains Mono for UI text — it's reserved strictly for code and technical labels
- Don't make cards full-width without the dark surface background — on `#0a0b0d`, cards need `#111318` to be perceptible


## 8. Responsive Behavior

### Breakpoints
| Name | Width | Key Changes |
|---|---|---|
| Mobile Small | ≤480px | Hero actions stack vertically; display text shrinks to 30px |
| Mobile | ≤768px | Nav links hidden; feature grid → 1 column; stats → stacked column; display text 36px |
| Desktop | >768px | Full layout; 2-column feature grid; horizontal stats row; full nav |

### Typography Scaling
- Display XL: `clamp(40px, 6vw, 64px)` — fluid scaling between breakpoints
- Heading XL: `clamp(28px, 4vw, 40px)` — fluid
- Letter-spacing on display: mobile reduces proportionally (-0.8px at 36px, -0.5px at 30px)

### Collapsing Strategy
- **Navigation**: links hidden at ≤768px (hamburger menu implied); logo + actions remain
- **Feature grid**: 2-col → 1-col at ≤768px, `gap: 16px` maintained
- **Stats**: flex row → flex column at ≤768px; `64px` gap → `32px`; divider lines hidden
- **Hero actions**: flex-wrap on mobile; full-width stacked buttons at ≤480px
- **Section padding**: 96–120px → 64–80px on tablet; hero 120px → 80px

### Touch Targets
- Buttons: `min-height: 40px` implied by padding; large variant `46px+`
- Nav links: `6px 10px` padding gives sufficient touch area
- Cards: hover state transitions retained but tap-friendly on mobile


## 9. Agent Prompt Guide

### Quick Color Reference
- Primary CTA: Amber (`#f5a623`)
- CTA hover: Amber Light (`#fbb84a`)
- Page Background: Base Black (`#0a0b0d`)
- Surface (cards): Surface Dark (`#111318`)
- Elevated Surface: `#1a1d24`
- Heading text: Near-White (`#f0f2f5`)
- Body text: Cool Gray (`#9aa3b2`)
- Muted text: `#5c6473`
- Default border: `rgba(255,255,255,0.10)`
- Subtle border: `rgba(255,255,255,0.06)`
- Accent border: `rgba(245,166,35,0.30)`
- Accent glow: `0 0 24px rgba(245,166,35,0.18)`
- Focus ring: `0 0 0 3px rgba(245,166,35,0.12)`

### Example Component Prompts

- "Create a hero section on `#0a0b0d` background. Headline at `clamp(40px,6vw,64px)` Plus Jakarta Sans weight 700, line-height 1.05, letter-spacing -1.5px, color `#f0f2f5`, font-feature-settings `'ss01','cv03'`. Gradient text span using `linear-gradient(135deg, #f5a623, #ffd166, #f5a623)` background-clip text. Subtitle at 18px weight 400, color `#9aa3b2`. Primary CTA button: `#f5a623` bg, `#0a0b0d` text, `12px` radius, `13px 28px` padding, hover adds `0 0 24px rgba(245,166,35,0.18)` glow. Outline button: transparent bg, `#f0f2f5` text, `1px solid rgba(255,255,255,0.10)` border."

- "Design a feature card on `#111318` background: `1px solid rgba(255,255,255,0.06)` border, `16px` radius, `28px 32px` padding, shadow `0 1px 3px rgba(0,0,0,0.40)`. Hover: border shifts to `rgba(255,255,255,0.10)`, shadow to `0 4px 16px rgba(0,0,0,0.50)`. 28px emoji icon, card title 18px weight 600 letter-spacing -0.2px `#f0f2f5`, body 16px weight 400 `#9aa3b2`."

- "Build a badge pill: background `rgba(245,166,35,0.12)`, text `#f5a623`, border `1px solid rgba(245,166,35,0.30)`, radius `9999px`, padding `4px 12px`, font 12px weight 500 Plus Jakarta Sans."

- "Create a sticky navigation bar: height `64px`, background `rgba(10,11,13,0.80)`, `backdrop-filter: blur(12px)`, border-bottom `1px solid rgba(255,255,255,0.06)`. Logo: 18px weight 700 letter-spacing -0.5px `#f0f2f5`. Nav links: 14px weight 500 `#9aa3b2`, hover color `#f0f2f5` + `#1a1d24` bg, radius `4px`. Right: ghost button (`transparent`, `#9aa3b2`) + primary amber CTA."

- "Design a CLI code block: background `#111318`, border `1px solid rgba(255,255,255,0.10)`, radius `12px`, padding `20px 28px`, shadow `0 4px 16px rgba(0,0,0,0.50)`. Top label: JetBrains Mono 10px weight 500 uppercase tracking 0.1em color `#5c6473`. Code line: JetBrains Mono 14px weight 400 color `#f0f2f5`."

### Iteration Guide
1. **Amber is the only color** — any element that draws the eye gets amber. If you're reaching for blue or green for a CTA, you've broken the system.
2. **OpenType features are identity** — always set `font-feature-settings: "ss01", "cv03"` on Plus Jakarta Sans, or it's just a generic sans-serif.
3. **Letter-spacing tracks with size** — at 64px use -1.5px; at 40px use -0.8px; at 18px use -0.2px; below 16px leave it normal.
4. **Borders are always rgba white, never solid** — `rgba(255,255,255,0.06)` for default, `0.10` on hover. Solid borders like `#333333` are a dead giveaway of a non-native dark UI.
5. **Reverse CTA text** — amber background (`#f5a623`) uses `#0a0b0d` text, not white. The contrast ratio demands it.
6. **Elevation = background color, not just shadow** — moving from `#0a0b0d` to `#111318` is itself elevation. Shadows reinforce; they don't do the work alone.
7. **The glow is a reward** — `0 0 24px rgba(245,166,35,0.18)` only on the primary CTA hover and the one highlighted card. Overusing it destroys the effect.
