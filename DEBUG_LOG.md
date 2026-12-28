# Engineering & Troubleshooting Log — LedgerGuard AI

A log of real environment, API, database, and parsing issues encountered and resolved while building this project.

## Issue #1: Git Remote URL Truncation & OAuth Passkey Loop
* **Date:** Dec 27, 2026
* **Symptom:** `git push -u origin main` failed with `fatal: repository 'https://github.com' not found`, followed by a Windows Security passkey prompt loop during browser authentication.
* **Root Cause:** The remote origin URL was truncated without the username/repository path, and Git Credential Manager launched a secondary browser without an active GitHub session.
* **Resolution:** Updated the remote endpoint using `git remote set-url origin https://github.com` and completed OAuth device/browser authorization.

## Issue #2: Windows PowerShell `PSSecurityException` on Virtual Environment Activation
* **Date:** Dec 28, 2026
* **Symptom:** Running `.\venv\Scripts\activate` threw `UnauthorizedAccess / PSSecurityException` because script execution was disabled.
* **Root Cause:** Default Windows PowerShell execution policy restricts unsigned local `.ps1` activation scripts.
* **Resolution:** Executed `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` and installed packages from `requirements.txt` inside the active `(venv)`.

## Issue #3: HTTP 404 `NOT_FOUND` on Deprecated Model ID
* **Date:** Dec 28, 2026
* **Symptom:** `client.models.generate_content()` failed with `404 NOT_FOUND` for `gemini-2.5-flash`.
* **Root Cause:** The legacy model endpoint was retired for new API keys.
* **Resolution:** Parsed the API error response and updated the model identifier to `gemini-3.5-flash-lite`, verifying live connectivity.
