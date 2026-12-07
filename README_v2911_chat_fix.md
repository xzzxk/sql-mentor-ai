# v2.9.1.1 — Chat UX

Install over v2.9.1. No new dependencies or database migration.
- Reopen last selected chat in the same browser tab, or most recent chat otherwise. Selection is checked against the authenticated user's chat list.
- Preserve selected task in session storage and save task ID with each new user message. For old chats without task metadata, select the task once again.
- First question names a chat if the title is still the default localized title.
- Scroll to latest message; highlight fenced code blocks and copy code separately.
- RAG uses the selected task; no semantic retrieval from the entire conversation is implemented.
- Local fictional demo only; existing ownership checks remain in place.

Run: `py -3.12 -X utf8 -m unittest discover -s tests -v` (67 tests), then `npm.cmd run build` in frontend. Restart backend and frontend. Test browser reload, task selection, follow-up source, title, copying and deletion manually.
