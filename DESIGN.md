---
name: Oceanic Travel Assistant
colors:
  surface: '#f8f9fa'
  surface-dim: '#d9dadb'
  surface-bright: '#f8f9fa'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f4f5'
  surface-container: '#edeeef'
  surface-container-high: '#e7e8e9'
  surface-container-highest: '#e1e3e4'
  on-surface: '#191c1d'
  on-surface-variant: '#404850'
  inverse-surface: '#2e3132'
  inverse-on-surface: '#f0f1f2'
  outline: '#707881'
  outline-variant: '#bfc7d1'
  surface-tint: '#006399'
  primary: '#005d90'
  on-primary: '#ffffff'
  primary-container: '#0077b6'
  on-primary-container: '#f3f7ff'
  inverse-primary: '#94ccff'
  secondary: '#00677d'
  on-secondary: '#ffffff'
  secondary-container: '#50d9fe'
  on-secondary-container: '#005c70'
  tertiary: '#00626f'
  on-tertiary: '#ffffff'
  tertiary-container: '#227c8a'
  on-tertiary-container: '#e7fbff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#cde5ff'
  primary-fixed-dim: '#94ccff'
  on-primary-fixed: '#001d32'
  on-primary-fixed-variant: '#004b74'
  secondary-fixed: '#b3ebff'
  secondary-fixed-dim: '#4cd6fb'
  on-secondary-fixed: '#001f27'
  on-secondary-fixed-variant: '#004e5f'
  tertiary-fixed: '#9feffe'
  tertiary-fixed-dim: '#83d3e1'
  on-tertiary-fixed: '#001f24'
  on-tertiary-fixed-variant: '#004f59'
  background: '#f8f9fa'
  on-background: '#191c1d'
  surface-variant: '#e1e3e4'
typography:
  headline-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 36px
  headline-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 22px
    fontWeight: '600'
    lineHeight: 28px
  title-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '600'
    lineHeight: 24px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-lg:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
    letterSpacing: 0.1px
  label-sm:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.5px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 8px
  turn_gap: 16px
  internal_padding: 12px
  container_margin: 16px
  chip_gap: 8px
---

## Brand & Style
The brand personality is that of a calm, expert navigator—reliable, tranquil, and hyper-efficient. The target audience includes frequent travelers and explorers who require immediate, digestible information without cognitive load. This design system adopts a **Corporate / Modern** aesthetic that blends the systematic rigor of Material Design 3 with the refined elegance of Apple’s Human Interface Guidelines. The emotional response is one of clarity and confidence, achieved through generous whitespace, high-quality typography, and a "deference" to content where the interface recedes to highlight travel itineraries, flight data, and recommendations.

## Colors
The palette is anchored by **Ocean Teal**, a professional and calming hue that evokes the depth of the sea and the clarity of the sky. The primary color is used for high-emphasis actions and user message bubbles. Secondary and tertiary teals provide accents for data visualization or status indicators. The surface is a pure White to maintain high contrast and a sense of cleanliness. Neutrals are kept cool-toned to prevent the UI from feeling muddy, ensuring that the "Ocean" theme remains crisp and modern.

## Typography
The typography strategy prioritizes legibility for mobile users in transit. **Plus Jakarta Sans** is utilized for headlines to provide a friendly, contemporary travel vibe. **Inter** serves as the functional workhorse for all body text and UI labels, mimicking the neutral, highly-readable characteristics of SF Pro and Roboto. Hierarchy is established through weight and subtle scale shifts, ensuring that even dense travel itineraries remain scannable.

## Layout & Spacing
The design system utilizes a **Fluid Grid** based on an 8dp rhythm. In the chat context, layout is driven by vertical stacking with a strict 16dp gap between message turns to distinguish between the sender and the assistant. Internal bubble padding is locked at 12dp to balance content density with touch-target comfort. Content margins follow the MD3 standard of 16dp from the screen edge, ensuring a safe area on all modern mobile devices.

## Elevation & Depth
This design system employs **Ambient Shadows** and tonal layering to create a sense of depth and hierarchy. Following MD3 principles, the header sits at Elevation 2 to remain visible as content scrolls beneath it. Chat bubbles are generally flat or Elevation 1 to maintain a clean aesthetic, while the pill-shaped input field uses a subtle Elevation 3 to appear "floated" and ready for interaction. Depth is used functionally: higher elevation indicates items that are interactive or temporarily overlaid on the primary conversation stream.

## Shapes
The shape language is consistently **Rounded**, leaning into the approachable nature of travel. Message bubbles utilize a 16px (1rem) corner radius, though user messages may have a sharper corner on the trailing edge to indicate directionality. The bottom input field and suggestion chips use a full **Pill-shaped** (32px+) radius to distinguish them as high-interaction elements, contrasting with the more structured rectangular cards used for hotel or flight details.

## Components
- **Chat Bubbles:** Assistant bubbles are surfaced in Light Gray (#F1F3F4) with text in Main Dark. User bubbles use the Primary Ocean Teal with White text. Bubbles are left/right aligned respectively.
- **Input Field:** A floating pill-shaped container at the bottom of the screen. Includes a "plus" icon for attachments on the left and a dedicated "send" arrow on the right.
- **Tappable Chips:** Outlined or tonal buttons used for quick-replies (e.g., "Book now," "Show more"). They feature an 8dp horizontal gap and 32dp height.
- **Elevated Headers:** A sticky top bar containing the assistant's name and status. It uses a White surface with a subtle MD3 bottom shadow.
- **Travel Cards:** For displaying flights or hotels, cards use a White surface with Elevation 1 and 12dp internal padding, featuring a primary-colored "View Details" button.
- **Progress Indicators:** A thin, Ocean Teal linear loader that appears just below the header during data fetching to maintain a distraction-free experience.