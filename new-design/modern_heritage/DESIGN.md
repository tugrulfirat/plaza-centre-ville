# Design System: Modern Heritage Editorial

## 1. Overview & Creative North Star

### Creative North Star: "The Architectural Curator"
This design system is not merely a website; it is an editorial exhibition. Inspired by the "Modern Heritage" of Plaza Centre-Ville, the system functions as a high-end digital curator—organizing content with the precision of an architect and the warmth of a gala host. 

We break the "template" aesthetic by favoring **intentional asymmetry** and **unapologetic whitespace**. Instead of filling every pixel, we use negative space as a luxury material, forcing the eye to appreciate the high-contrast tension between the sharp, functional utility of Public Sans and the romantic, fluid elegance of Noto Serif (as a high-fidelity surrogate for Cormorant Garamond). This system prioritizes depth through tonal layering over structural lines, ensuring the experience feels breathable, professional, and bespoke.

---

## 2. Colors

The palette is anchored by the tension between "Deep Charcoal" and "Warm Off-White," accented by metals that feel earned, not applied.

### The "No-Line" Rule
**Explicit Instruction:** Designers are prohibited from using 1px solid borders for sectioning or containment. Traditional lines create a "boxed-in" feeling that contradicts our architectural North Star. Boundaries must be defined through:
- **Background Tonal Shifts:** A section using `surface-container-low` (#f4f3f1) placed against the `background` (#faf9f7).
- **Whitespace Isolation:** Using the Spacing Scale (12, 16, or 20) to separate conceptual blocks.

### Surface Hierarchy & Nesting
Treat the UI as a series of physical layers of fine paper.
- **Base Layer:** `surface` (#faf9f7) for the main canvas.
- **Elevation 1:** `surface-container-low` (#f4f3f1) for secondary content blocks.
- **Elevation 2:** `surface-container-highest` (#e3e2e0) for interactive elements like cards or inputs.

### Signature Textures
- **The "Glass" Rule:** Floating elements (like navigation bars or modal overlays) should utilize a semi-transparent `surface` color with a `backdrop-blur` of 20px. This allows the atmospheric photography of the venue to bleed through, softening the interface.
- **Subtle Gradients:** For primary CTAs, use a 45-degree linear gradient transitioning from `secondary` (#715b3e) to `secondary_container` (#f9dbb7) to mimic the way light hits polished gold or brass.

---

## 3. Typography

Typography is the primary driver of the brand's voice. We use a "Scale of Extremes" to create a premium editorial feel.

- **Display & Headlines (Noto Serif):** These are the "Heritage" elements. Use `display-lg` for hero statements. To achieve the "Modern Heritage" look, utilize italics for specific keywords within a sentence to add a human, curated touch (e.g., "The room that *breathes*").
- **Body & Labels (Public Sans):** These represent "Modern Utility." All functional information—capacities, dimensions, and technical specs—must be set in Public Sans. 
- **Hierarchy of Intent:** 
    - **Authority:** Headlines in Noto Serif at `headline-lg`.
    - **Utility:** Data points and labels in `label-md` using `letter-spacing: 0.05em` for a sophisticated, technical look.
    - **Narrative:** Body copy in `body-lg` with a generous line-height (1.6) to ensure the text feels like an invited read, not a wall of data.

---

## 4. Elevation & Depth

We eschew "material" shadows in favor of **Tonal Layering**.

- **The Layering Principle:** Depth is achieved by "stacking." A `surface-container-lowest` (#ffffff) card sitting on a `surface-container` (#efeeec) section creates a natural lift that feels like physical stationery.
- **Ambient Shadows:** Only use shadows for floating components (e.g., active dropdowns). Shadows must be "Ambient": 
    - **Color:** `on-surface` (#1a1c1b) at 4-6% opacity.
    - **Blur:** 40px to 60px.
    - **Offset:** Y: 10px to 20px. 
    - *Avoid dark, tight shadows at all costs.*
- **The "Ghost Border" Fallback:** If accessibility requires a container boundary, use the `outline-variant` token at **15% opacity**. It should be felt, not seen.

---

## 5. Components

### Buttons
- **Primary:** High-contrast `on-primary_fixed` (#1c1c1a) background with `surface` (#faf9f7) text. 0px corner radius. Padding: `1rem` (top/bottom) by `2.75rem` (left/right).
- **Secondary:** Transparent background with a "Ghost Border" and `on-surface` text. 
- **Tertiary:** Text-only with a 1px `on-surface` underline offset by 4px.

### Input Fields
- **Refined Forms:** Use `surface-container-highest` (#e3e2e0) for the input background. No bottom border; instead, use a subtle 10% `outline` when focused. Labels should be `label-md` in Public Sans, positioned above the field for clarity.

### Cards & Modular Blocks
- **The Grid-Breaker:** Cards should not always be uniform. In a "Four Venues" section, vary the height of imagery to create a masonry-style rhythm.
- **Forbid Dividers:** Horizontal lines are banned. Use `spacing-12` (4rem) to separate list items or content blocks. 

### Signature Component: The "Atmo-Block"
A modular layout block that pairs a large-scale `notoSerif` headline with a `publicSans` data point (e.g., "18ft Ceilings"), overhanging a high-resolution image by 40px to create a sense of three-dimensional space.

---

## 6. Do's and Don'ts

### Do
- **Use "Golden" Emphasis:** Use the `secondary` (#715b3e) gold token only for high-value interactions or key words.
- **Embrace Asymmetry:** Place a column of text off-center to let the "architectural" background breathe.
- **Full-Bleed Imagery:** Use images that span the full width of the viewport to showcase the venue's scale, then overlay content in a contained `surface` block.

### Don't
- **No Rounded Corners:** `roundedness: 0px` is absolute. All elements must be sharp, reflecting the venue's architectural precision.
- **No Heavy Outlines:** Never use 100% opaque borders. It cheapens the "Modern Heritage" feel.
- **No Default Grids:** Avoid the "3-column card row." Try a 2/3 and 1/3 split or overlapping containers to create a custom, editorial layout.
- **No Clutter:** If a piece of information isn't vital to the "Celebration" or "Corporate" story, remove it. Luxury is the absence of noise.