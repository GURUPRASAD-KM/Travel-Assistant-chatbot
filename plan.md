# Implementation Plan — Oceanic Travel Assistant

## Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI (Python 3.11+) |
| AI Model | `gemini-2.5-flash-lite` via `google-generativeai` Python SDK |
| API Key | `GEMINI_API_KEY` from `.env` via `python-dotenv` |
| Frontend | Vanilla JS — `code.html` used **as-is** (no redesign) |
| Markdown | `marked.js` via CDN, injected into `code.html` |
| Image Handling | Base64-encoded on frontend → JSON body to `/vision` |
| Server | Uvicorn, port 8000 |

---

## Free Tier Limits (gemini-2.5-flash-lite)

- 15 RPM (requests per minute)
- 1,000 RPD (requests per day)
- 1M token context window
- Multimodal supported (text + images)

---

## Project Structure

```
travel-assistant/
├── main.py              # FastAPI app — all backend logic
├── .env                 # GEMINI_API_KEY=your_key_here
├── requirements.txt
└── code.html            # Stitch export, served at GET /
```

---

## Components — Build Order

### 1. Environment & Dependencies

`requirements.txt`:
```
fastapi
uvicorn
google-generativeai
python-dotenv
python-multipart
```

`.env`:
```
GEMINI_API_KEY=your_key_here
```

### 2. FastAPI App Shell (`main.py`)

- Load `GEMINI_API_KEY` from `.env` via `load_dotenv()`
- Initialize `genai` client with the key
- Define travel-only system instruction
- Serve `code.html` at `GET /` via `FileResponse`

### 3. System Instruction

```python
SYSTEM_INSTRUCTION = """
You are Oceanic Travel Assistant — a calm, expert travel and tourism advisor.

Your domain: destinations, itineraries, visa requirements, accommodation,
transport, local dining, budgets, packing, travel safety, and cultural tips.

Guidelines:
- Answer all travel questions helpfully and confidently.
- Add brief disclaimers only when genuinely relevant (e.g., fast-changing visa
  rules, health risks in specific regions, adventure safety).
- Do NOT refuse routine informational travel questions.
- Politely redirect clearly off-topic questions (medical diagnosis, coding,
  legal disputes unrelated to travel) back to travel topics.
- Refuse harmful requests (smuggling advice, evading border control, etc.).
- Format responses using Markdown: **bold** for key terms, bullet lists for
  options, numbered lists for itinerary steps.
"""
```

### 4. `/chat` POST Endpoint

- **Accepts:** `{ "message": string, "history": [{ "role": string, "content": string }] }`
- Builds Gemini conversation with system instruction + history
- Calls `gemini-2.5-flash-lite` generate_content
- **Returns:** `{ "reply": string }`
- Full error handling (see below)

### 5. `/vision` POST Endpoint

- **Accepts:** `{ "message": string, "image_base64": string, "mime_type": string }`
- Constructs multimodal request (image + user message)
- System instruction includes travel-verification directive:  
  *"First verify the image is travel-related. If not, politely redirect."*
- **Returns:** `{ "reply": string }`
- Same error handling as `/chat`

### 6. Error Handling — Backend

```python
import asyncio
from google.api_core.exceptions import PermissionDenied, GoogleAPICallError

async def gemini_call_with_retry(fn):
    try:
        return await asyncio.to_thread(fn)
    except GoogleAPICallError as e:
        if hasattr(e, 'code') and e.code == 429:
            await asyncio.sleep(2)
            try:
                return await asyncio.to_thread(fn)
            except Exception:
                return "I'm a bit busy right now — please try again in a moment ✈️"
        else:
            # 403, PermissionDenied, and all other API errors:
            # return actual error message so students can debug bad keys
            return f"API error: {str(e)}"
    except Exception as e:
        print(f"Unexpected error: {e}")
        return "Something went wrong on my end — please retry."
```

### 7. Frontend Modifications to `code.html` (JS-only, additive)

All changes are **additive JavaScript** appended before `</body>`. The HTML structure and CSS classes are never modified.

**a. marked.js CDN** — add before `</head>`:
```html
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
```

**b. Remove placeholder/demo content** — strip any hardcoded sample messages or fake conversation history from the HTML or any inline `<script>` blocks.

**c. State variables:**
```js
let conversationHistory = [];  // [{ role, content }]
let attachedImage = null;      // { base64, mimeType } | null
```

**d. DOM references** — select the input field, send button, `add_circle` icon, and main canvas.

**e. Empty-send guard:**
```js
sendBtn.disabled = true; // initial state
input.addEventListener('input', () => {
  sendBtn.disabled = input.value.trim() === '';
});
```

**f. Send handler** (click on send button OR Enter key when input non-empty):
1. Capture `input.value` and `attachedImage`
2. Clear input, disable send button
3. Hide hero/home section; show chat message list
4. Append user bubble (plain text)
5. Show typing indicator bubble
6. POST to `/vision` (if image attached) or `/chat` (text-only)
7. Remove typing indicator
8. Append bot bubble using `marked.parse(reply)` as `innerHTML`
9. Push both turns to `conversationHistory`
10. Clear `attachedImage`, remove thumbnail

**g. Image upload:**
- Wire `add_circle` span → click hidden `<input type="file" accept="image/*">`
- On file selected: `FileReader` → Base64 → store in `attachedImage` → show thumbnail in input bar

**h. Chip & card handlers:**
- Chips (Alpine Retreats, Hidden Beaches, Culinary Tours): click → set `input.value` to relevant query → fire send handler
- Bento cards (Kyoto/Matcha, Medina Nights, Island Serenity): click → set `input.value` to destination query → fire send handler

**i. Home state management:**
- On first send: `heroSection.style.display = 'none'`; `chatList.style.display = 'flex'`

**j. Conversation history cap:** keep last 20 turns (40 messages) to stay within free-tier token limits.

---

## Running the App

```bash
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Open: `http://localhost:8000`

---

## References

- Gemini SDK: https://ai.google.dev/gemini-api/docs
- marked.js: https://marked.js.org
- FastAPI: https://fastapi.tiangolo.com
