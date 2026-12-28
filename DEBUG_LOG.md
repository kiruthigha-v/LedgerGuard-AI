# Engineering & Troubleshooting Log — LedgerGuard AI

A log of real environment, API, database, and parsing issues encountered and resolved while building this project.

## Issue #1: Git Remote URL Truncation & OAuth Passkey Loop
* **Date:** Dec 27, 2026
* **Symptom:** `git push -u origin main` failed with `fatal: repository 'https://github.com' not found`, followed by a Windows Security passkey prompt loop during browser authentication.
* **Root Cause:** The remote origin URL was truncated without the username/repository path, and Git Credential Manager launched a secondary browser without an active GitHub session.
* **Resolution:** Updated the remote endpoint using `git remote set-url origin https://github.com` and completed OAuth device/browser authorization.
