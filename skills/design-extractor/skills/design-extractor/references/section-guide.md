# Section Writing Guide

Detailed guidance for each of the 9 sections in a DESIGN.md.

---

## Section 1: Visual Theme & Atmosphere

**Purpose:** Give a coding AI (or human) the emotional and aesthetic *feel* of the brand before any tokens. This is what separates a great DESIGN.md from a CSS dump.

**Format:** 3–4 paragraphs of prose. End with a **Key Characteristics** bullet list (8–12 items).

**What to cover:**
- The overall mood/vibe: dark vs. light, technical vs. warm, minimal vs. expressive
- The defining font choice and what it communicates
- The signature color usage pattern (monochromatic? accent-first?)
- Any distinctive technique that makes this site immediately recognizable (e.g., Stripe's blue-tinted shadows, Linear's 510 font weight, Vercel's shadow-as-border)

**Key Characteristics bullets** should be the most specific, memorable facts — not generic descriptions:
- BAD: "Uses a sans-serif font"
- GOOD: "Inter Variable with `'cv01', 'ss03'` enabled — transforms it from generic Inter into Linear's typeface"

---

## Section 2: Color Palette & Roles

**Purpose:** Every color used in the system, organized by semantic role.

**Format:** Subheadings by role group, then bullet list: `**Name** (\`hex\`): description of use`.

**Role groups to cover:**
- Background Surfaces (page bg, surface, panel, elevated card)
- Text & Content (primary, secondary, muted, disabled)
- Brand & Accent (primary action color, hover, pressed states)
- Status Colors (success, error, warning, info)
- Border & Divider (default border, subtle, focus ring)
- Shadow Colors (if rgba values used in box-shadows)
- (Optional) Gradient colors if gradients are prominent

**Tips:**
- For dark-mode sites: the background surface hierarchy is critical — list all levels
- Always note CSS variable name if present: `--color-primary` alongside the hex
- For rgba borders/shadows: show the full `rgba()` value, not just hex

---

## Section 3: Typography Rules

**Purpose:** Complete typographic system — fonts, weights, sizes, and usage rules.

**Format:** 
1. Font Family subsection (primary, secondary/display, monospace + OpenType features)
2. Hierarchy table
3. Principles subsection (3–7 rules)

**Typography table columns:**
| Role | Font | Size | Weight | Line Height | Letter Spacing | Notes |

**Role names to cover** (adapt to the system):
Display XL / Display Large / Display / Heading 1–3 / Body Large / Body / Body Small / Caption / Label / Micro / Link variants / Mono variants

**Principles** should call out the *rules*, not just describe the table:
- "510 is the signature weight" (Linear)
- "Weight 300 at display sizes — headlines don't shout" (Stripe)
- "Negative letter-spacing scales with size: -2.4px at 48px" (Vercel)

---

## Section 4: Component Stylings

**Purpose:** Specific, implementable specs for the key UI components.

**Format:** One subsection per component, with named variants. Use bullet lists of properties.

**Components to cover (minimum):**
1. Buttons — primary, secondary/ghost, icon-only, destructive
2. Cards/Panels — background, border, radius, shadow, padding
3. Navigation/Header — background, sticky behavior, link styles
4. Input Fields — background, border, focus state, placeholder
5. Badges/Pills — background, text, border, radius
6. (If prominent) Modals/Dialogs, Dropdowns, Tooltips, Tabs

**For each component include:**
- Background (exact value, including opacity)
- Text color
- Border (1px solid X vs shadow-as-border vs none)
- Border radius
- Padding
- Hover/focus state
- Typical use case

---

## Section 5: Layout Principles

**Purpose:** The grid, spacing, and container system.

**Format:** Subsections for Container/Max-Width, Grid, Spacing Scale, Section Padding.

**Cover:**
- Max content width (common: 1200px, 1280px, 1440px)
- Column grid system (12-col? 4-col on mobile?)
- Base spacing unit (4px, 8px)
- Common padding values for sections, cards, buttons
- Whether the site uses a consistent spacing scale or custom values

---

## Section 6: Depth & Elevation

**Purpose:** How the site communicates visual hierarchy through depth — shadows, borders, background stepping.

**Format:** Table or list of elevation levels with exact CSS values, plus a philosophy note.

**Cover:**
- Level 0 (flat, no elevation)
- Level 1 (subtle lift — toolbars, inline elements)
- Level 2 (card, panel)
- Level 3 (dropdown, popover)
- Level 4 (modal, dialog)
- Focus ring / focus shadow

**Philosophy note:** Is elevation via shadows? Border-as-shadow? Background luminance stepping? This is brand-defining.

---

## Section 7: Do's and Don'ts

**Purpose:** Concrete guardrails for an AI agent building with this system.

**Format:** Two lists — Do and Don't — each with 6–10 items.

**Good Do/Don't rules:**
- Reference specific values, not vague principles
- Call out the most common mistakes an AI would make
- Reinforce the most distinctive/unusual choices that an AI might "correct" to a generic version

**Examples:**
- DON'T use pure white (`#ffffff`) as primary text — use `#f7f8f8` (prevents eye strain on dark bg)
- DO use shadow-as-border: `rgba(0,0,0,0.08) 0px 0px 0px 1px` instead of CSS border (Vercel)
- DON'T introduce warm colors into UI chrome — palette is cool gray + brand accent only

---

## Section 8: Responsive Behavior

**Purpose:** How the layout and typography adapt across screen sizes.

**Format:** Breakpoints table + subsections on Touch Targets, Collapsing Strategy, Image Behavior.

**Breakpoints table:**
| Name | Width | Key Changes |

**Cover:**
- When navigation collapses to hamburger
- How display text scales (specific px values at each breakpoint)
- Grid column changes
- Section padding changes on mobile

---

## Section 9: Agent Prompt Guide

**Purpose:** The most actionable section — copy-pasteable prompts for a coding AI.

**Format:** Three subsections:

### Quick Color Reference
A compact key-value list of the 8–12 most-used colors by semantic role:
```
- Primary CTA: Brand Indigo (#5e6ad2)
- Page Background: Marketing Black (#08090a)
- Heading text: Primary White (#f7f8f8)
```

### Example Component Prompts
4–5 complete prose prompts that could be fed directly to an AI:
- Hero section
- Card component
- Badge/pill
- Navigation
- One more unique to this brand's components

Each prompt should include: element, background color, font specs (px, weight, letter-spacing, color), and interactive state.

### Iteration Guide
5–7 numbered rules — the most important things to remember when building in this design system. These are the "if you remember nothing else, remember these" rules.
