---
name: design-extractor
description: >-
  Analyzes any website URL and produces a comprehensive DESIGN.md file
  capturing its complete design system — colors, typography, components, layout
  principles, elevation, and responsive behavior — formatted for use as context
  for AI coding agents. Use this skill whenever a user wants to extract,
  document, or replicate the design system of a website. Triggers include:
  create a DESIGN.md for a site, extract the design system from a URL,
  I want to build something that looks like this site, reverse-engineer a
  brand's design, document the style of a website, or any similar request to
  capture and codify a site's visual identity for use in code generation.
  Also triggers when a user uploads a screenshot of a website and wants its
  design system documented.
---

# Design Extractor Skill

Given a website URL, analyze its design system and produce a comprehensive `DESIGN.md` — a ~300–400 line document formatted so a coding AI can faithfully reproduce the site's visual identity.

See `references/example-output.md` for a full reference example, and `references/section-guide.md` for guidance on writing each section.

---

## Step 1: Gather Design Data

Use ALL available methods in parallel to maximize data quality. Do not skip methods even if one succeeds.

### Method A: CSS Extraction via Bash (try first)

```bash
mkdir -p /tmp/design-extract
# Fetch the HTML
curl -sL -A "Mozilla/5.0 (compatible)" "<URL>" -o /tmp/design-extract/page.html

# Extract stylesheet URLs from HTML
grep -oP '(?<=href=")[^"]+\.css[^"]*' /tmp/design-extract/page.html | head -20

# Fetch the most important stylesheet(s)
curl -sL "<stylesheet-url>" -o /tmp/design-extract/main.css
```

If CSS is available, analyze it for:
- All color values and CSS custom properties (`--color-*` variables)
- Font families, `@font-face`, Google Fonts / Typekit imports
- `font-feature-settings` values (these are brand-defining)
- `box-shadow`, `border-radius`, `transition` patterns
- Breakpoints in `@media` queries

### Method B: Web Search (always run this)

Search for the brand's public design resources:
1. `"[brand] design system"` or `"[brand] brand guidelines"`
2. `"[brand] figma community"` or `"[brand] figma design"`
3. `"[brand] CSS variables"` or `"[brand] color tokens"`
4. `"[brand] typography font"` — often in design blog posts or changelogs

Also search: `site:github.com [brand] design-tokens` or `site:github.com [brand] design-system`

### Method C: Existing Knowledge

For well-known brands and products (Linear, Stripe, Vercel, Notion, Figma, Apple, Airbnb, Spotify, etc.), Claude has reliable training knowledge of their design systems. Use it confidently — but note in the document where values are inferred vs. confirmed.

### Method D: User-Provided Materials

If the site is proprietary or access fails, ask the user to provide:
- A screenshot of the homepage (Claude can visually analyze colors, fonts, layout)
- The output of browser DevTools → Network → Filter: CSS → copy-paste key CSS
- A link to the brand's public Figma file or design documentation

---

## Step 2: Extract Design Tokens

After gathering data, systematically extract each category:

### 2a. Fonts
- Identify **primary font** (headings + body), **display font** (if separate), **monospace** (code)
- Note the source: Google Fonts, Adobe Fonts, self-hosted, system fonts
- Critical: record `font-feature-settings` — e.g., `"cv01", "ss03"` (Linear), `"ss01"` (Stripe), `"tnum"` (tabular numbers)
- Note variable font axes (`font-variation-settings`) and weight range used

### 2b. Color System

Extract colors directly from the CSS file using grep:
```bash
grep -oP '(#[0-9a-fA-F]{3,8}|rgba?\([^)]+\)|hsl[a]?\([^)]+\))' /tmp/design-extract/main.css | sort | uniq -c | sort -rn | head -40
```

Classify every meaningful color by role:
| Role Group | What to identify |
|---|---|
| Backgrounds | Page canvas, surface, panel, elevated card — list all depth levels |
| Text | Primary, secondary, muted, disabled, placeholder |
| Brand / Accent | Primary CTA, hover, pressed, secondary action |
| Border / Divider | Solid borders, semi-transparent borders, divider lines |
| Status | Success, error, warning, info |
| Shadows | `rgba()` values in `box-shadow` — these are often brand-colored |

### 2c. Spacing & Shape
- Border-radius vocabulary (pill=9999px, rounded=8-12px, soft=4-6px, sharp=2-4px)
- Base spacing unit (4px grid vs 8px grid)
- Button padding, card padding, section padding

### 2d. Component Patterns
From HTML structure + CSS, note how these components are built:
- Buttons (primary, secondary/ghost, icon-only)
- Cards/panels
- Navigation bar / header
- Input fields
- Badges / pills
- Any brand-distinctive component

### 2e. Shadows & Elevation
- All `box-shadow` values
- Elevation strategy: shadows? border-as-shadow? background-luminance stepping? all three?
- Inset shadows (depth effect common in dark-mode)

---

## Step 3: Visual Impression Analysis

Beyond tokens, synthesize the design's *character* — this is what makes a DESIGN.md excellent rather than just a CSS dump.

Answer these before writing:
1. **What's the first impression?** (e.g., "cold precision-engineering", "warm minimalism", "luxurious fintech")
2. **Light or dark native mode?** What does the canvas color communicate?
3. **What's the signature move?** Every great design has one non-obvious trick (Stripe's blue-tinted shadows, Linear's weight 510, Vercel's shadow-as-border, Apple's blur + vibrancy)
4. **What would look *wrong*?** Identifying the anti-pattern reveals the rule (e.g., "pure white text feels harsh on Linear's near-black bg")
5. **What color tells the whole story?** Usually one accent color defines the brand

---

## Step 4: Write the DESIGN.md

Produce the document in this exact 9-section structure:

```
# Design System Inspiration of [Brand Name]

## 1. Visual Theme & Atmosphere
## 2. Color Palette & Roles
## 3. Typography Rules
## 4. Component Stylings
## 5. Layout Principles
## 6. Depth & Elevation
## 7. Do's and Don'ts
## 8. Responsive Behavior
## 9. Agent Prompt Guide
```

See `references/section-guide.md` for detailed writing guidance per section.

**Quality bar:**
- **Section 1**: Rich prose (3–4 paragraphs) + Key Characteristics bullets. No generic descriptions — specific, memorable observations only.
- **Section 2**: Every color grouped by semantic role with hex codes + CSS var names if present.
- **Section 3**: Full hierarchy table (at least 8 roles) + Principles subsection with 3–7 named rules.
- **Section 4**: At least 5 components with named variants and specific property values.
- **Section 7**: At least 6 Do's and 6 Don'ts — reference specific hex values, not vague rules.
- **Section 9**: Quick Color Reference + 4–5 copy-pasteable component prompts + Iteration Guide (5–7 rules).

**Target length: 300–400 lines.**

---

## Step 5: Save and Present

Save the output as `DESIGN.md` in the user's current working directory (or wherever they specify).

Present the file with a brief summary of: what site was analyzed, key design signatures identified, and confidence level (extracted from CSS / inferred from visual analysis / synthesized from knowledge).

---

## Output Quality Checklist

Before presenting, verify:
- [ ] Section 1 reads as design criticism, not a list of facts
- [ ] All hex values are in `#rrggbb` format (or `rgba()` for transparency)
- [ ] Typography table has at least 8 rows
- [ ] Section 7 Do's and Don'ts reference specific values
- [ ] Section 9 component prompts are copy-pasteable as-is
- [ ] No vague placeholder values — every entry is specific and actionable

---

## Reference Files

- `references/section-guide.md` — Detailed writing guidance for each of the 9 sections
- `references/example-output.md` — Full ~310-line reference DESIGN.md (Vercel)
- `scripts/fetch_site.py` — Python script to fetch HTML + linked CSS
- `scripts/extract_colors.py` — Python script to analyze and rank colors in CSS
