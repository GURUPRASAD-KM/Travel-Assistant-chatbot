# Product Requirements Document — Oceanic Travel Assistant

## Vision

Oceanic Travel Assistant is a mobile-first AI chatbot specialized exclusively in travel and tourism. It gives users confident, friendly, expert-level guidance on destinations, itineraries, visas, accommodation, transport, local dining, and travel logistics — powered by `gemini-2.5-flash-lite`. The UI is built on the "Oceanic Travel Assistant" design system (calm teal palette, Plus Jakarta Sans headlines, immersive hero imagery) exported from Google Stitch. Users should feel like they are consulting a knowledgeable travel guide — not fighting through a paranoid refusal system.

---

## Target User

- Age 20–45, independent leisure and business travelers
- Planning domestic or international trips via smartphone
- Appreciates visually rich, editorial-quality UI
- May upload destination photos, hotel screenshots, or travel itinerary images for context

---

## Must-Have Features

### 1. Domain-Specialized Chat
- The bot answers **only** travel and tourism questions.
- It is **helpful, not paranoid**. It confidently answers: visa requirements, best travel seasons, packing tips, local customs, budget estimates, itinerary suggestions, health-for-travel advisories, safety tips, cultural etiquette.
- Where naturally relevant (health abroad, adventure risks, rapidly changing entry rules), it adds **brief, natural disclaimers** — not walls of boilerplate.
- **Refusal triggers (narrow list only):**
  - Requests clearly off-topic (medical diagnosis, coding help, legal disputes unrelated to travel)
  - Requests for harmful content (smuggling, evading border security, illegal activities)
  - Attempting to book actual transactions (bot informs; it does not transact)

### 2. Image Upload with Topic Verification
- Users attach an image via the `add_circle` icon in the input bar.
- The `/vision` endpoint sends the image + user message to Gemini with a directive to verify the image is travel-related first.
- **Travel-related image** → Gemini responds contextually (landmark ID, destination tips, hotel review, itinerary reading).
- **Non-travel image** → Bot replies: *"This image doesn't look travel-related. Try uploading a destination photo, hotel, map, or itinerary and I'll help you plan!"*

### 3. Empty Message Guard
- Send button is **visually disabled** and **non-interactive** when the text input is empty or whitespace-only.
- Activates only when at least one non-whitespace character is present.
- Enforced in the frontend — zero empty POST requests reach the backend.

### 4. Markdown Rendering
- `gemini-2.5-flash-lite` natively outputs Markdown (`**bold**`, `*italic*`, bullets, numbered steps).
- All bot responses rendered as formatted HTML in chat bubbles via `marked.js` (CDN).
- Raw `*` and `**` symbols must **never** be visible to the user.

### 5. Suggestion Chips & Cards → Real Queries
- The three chips (**Alpine Retreats**, **Hidden Beaches**, **Culinary Tours**) send real pre-filled travel queries to `/chat` when tapped.
- Tapping a Trending Experiences card (Kyoto/Matcha, Medina Nights, Island Serenity) pre-fills and sends a relevant destination query.
- After the first message is sent, the hero/home content is hidden and the live chat message list takes over the main canvas.

### 6. Error Handling (User-Visible)

| Condition | User Sees in Chat |
|---|---|
| HTTP 429, retry also fails | "I'm a bit busy right now — please try again in a moment ✈️" |
| HTTP 403 / `PermissionDenied` / `GoogleAPICallError` | Actual error string verbatim (e.g., `"API key is invalid or has no permissions for this project"`) |
| Any other unhandled exception | "Something went wrong on my end — please retry." |

---

## Non-Goals

- No real bookings or transactions (v1)
- No user authentication or persistent chat history
- No multi-language support (v1)
- No voice input (v1)
- No redesign of `code.html` — only JS wiring, `marked.js` injection, and demo-data removal are permitted

---

## Success Criteria

| Metric | Target |
|---|---|
| Domain refusal false positives | < 5% (bot must NOT refuse routine travel questions) |
| Markdown rendering | 100% of responses render as formatted HTML — zero raw `**` visible |
| Empty-send guard | 0 empty messages reach the backend |
| Image verification | Travel images answered; non-travel gracefully redirected |
| 429 recovery | 1 retry with 2s backoff; friendly message on second failure |
| 403 visibility | Actual API error shown in chat for immediate debugging |
| Page load | < 2 seconds on mobile (4G) |
