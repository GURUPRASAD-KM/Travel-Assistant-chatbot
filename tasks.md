# Build Tasks — Oceanic Travel Assistant

Execute in order. Each task is small, testable, and unambiguous.

---

**Task 1 — Scaffold the project folder**
Create the project folder containing `main.py`, `requirements.txt` (fastapi, uvicorn, google-generativeai, python-dotenv, python-multipart), `.env` with `GEMINI_API_KEY=your_key_here`, and `code.html` copied from the Stitch export. Add `.env` to `.gitignore` immediately.

**Task 2 — Initialize FastAPI and load the API key**
In `main.py`, call `load_dotenv()` to read `.env`, retrieve `GEMINI_API_KEY` via `os.getenv`, and initialize the `google-generativeai` client. Define the travel-only `SYSTEM_INSTRUCTION` string as specified in `plan.md` (helpful tone, narrow refusal list). If the key is missing at startup, raise a clear `RuntimeError`.

**Task 3 — Serve `code.html` at `GET /`**
Add a FastAPI route `GET /` that returns `code.html` via `FileResponse`. Run `uvicorn main:app --port 8000` and confirm the Stitch UI loads in the browser before touching any AI logic.

**Task 4 — Build the `/chat` POST endpoint**
Accept `{ "message": string, "history": array }`, reconstruct the Gemini conversation from history, append the new user message, call `gemini-2.5-flash-lite` with the system instruction, and return `{ "reply": string }`. Test with `curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d '{"message":"Best time to visit Kyoto?","history":[]}'` and confirm a real Gemini response before moving on.

**Task 5 — Build the `/vision` POST endpoint**
Accept `{ "message": string, "image_base64": string, "mime_type": string }`, construct a multimodal Gemini request with the decoded image bytes and the user message, include a directive in the prompt to verify the image is travel-related and redirect gracefully if not, and return `{ "reply": string }`.

**Task 6 — Implement 429 retry and 403/GoogleAPIError handling**
Wrap all Gemini calls in an async retry helper: on HTTP 429, `await asyncio.sleep(2)` and retry once — if the second call also fails, return `"I'm a bit busy right now — please try again in a moment ✈️"`. On HTTP 403, `PermissionDenied`, or any other `GoogleAPICallError`, return the **actual error string** (e.g., `"API error: 403 API key is invalid..."`) directly in the `reply` field — never swallow it as the generic busy message, because students need to see it to debug bad API keys.

**Task 7 — Remove all demo/placeholder content from `code.html`**
Search `code.html` for any hardcoded sample chat messages, fake bot replies, static conversation arrays, or placeholder response text and delete them entirely. The chat canvas must be completely empty on page load; only real Gemini responses appear after the user sends a message.

**Task 8 — Inject `marked.js` and wire Markdown rendering**
Add `<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>` to `code.html` before `</head>`. In the JS send handler, insert every bot reply into its bubble using `bubble.innerHTML = marked.parse(reply)` so that Gemini's `**bold**`, `*italic*`, bullet lists, and numbered lists all render as proper HTML — never as raw symbols.

**Task 9 — Add the empty-send guard**
In `code.html`'s appended JavaScript, set `sendBtn.disabled = true` on page load, then attach an `input` event listener to the text field that enables the send button only when `input.value.trim().length > 0` and disables it again when the field is cleared. Also prevent send on Enter key when the input is empty or whitespace-only.

**Task 10 — Wire the send handler to `/chat`**
On send button click or Enter key (when input is non-empty): capture and clear the input, append a right-aligned user bubble, show a typing indicator, POST `{ message, history }` to `/chat`, remove the typing indicator, render the `marked.parse(reply)` response in a left-aligned bot bubble, and append both turns to the local `conversationHistory` array. Cap history at 20 turns (40 messages total).

**Task 11 — Wire the image upload to `/vision`**
Connect the `add_circle` icon to open a hidden `<input type="file" accept="image/*">`. On file selection, read it as Base64 via `FileReader`, store `{ base64, mimeType }` in `attachedImage`, and display a small thumbnail preview inside the input bar. When the user sends, POST to `/vision` instead of `/chat` and clear `attachedImage` plus the thumbnail preview afterward.

**Task 12 — Wire suggestion chips and Trending Experience cards**
Add `click` listeners to all three suggestion chips (Alpine Retreats → `"Tell me about alpine retreat destinations in Europe"`, Hidden Beaches → `"What are some hidden, off-the-beaten-path beaches worth visiting?"`, Culinary Tours → `"Recommend destinations famous for their food and culinary tours"`). Also add click listeners to all three bento cards (Kyoto/Matcha → `"I want to experience a traditional Japanese tea ceremony in Kyoto — how do I plan this trip?"`, Medina Nights → `"Plan a cultural trip to Marrakech, Morocco for me"`, Island Serenity → `"What are the best Maldives islands for a luxury escape?"`). Each click sets the input value, enables the send button, and immediately fires the send handler.

**Task 13 — Hide hero content after first message**
On the first successful send, hide the immersive hero `<section>`, the suggestion chips `<section>`, and the Trending Experiences `<section>` by setting their `display` to `none`. Make the chat message list visible and ensure it scrolls smoothly to the latest message after each new reply.

**Task 14 — End-to-end smoke test and final cleanup**
Start the server and verify all of the following: (a) Send button is disabled on load and enables on typing; (b) a travel text question returns a Markdown-rendered response with no raw `**`; (c) a non-travel image returns the redirect message; (d) a travel image returns a helpful contextual response; (e) a chip/card tap triggers a real conversation; (f) the hero content disappears after the first message; (g) conversation history is maintained across multiple turns; (h) `.env` is confirmed in `.gitignore` and the API key is not hardcoded anywhere in `main.py` or `code.html`.
