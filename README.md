# 🌿 Instagram Bio Auto-Shuffler

Automated daily Instagram bio updater built with Python and GitHub Actions. Automatically rotates your Instagram biography line from a curated list of quotes without requiring password logins or risking account security challenges.

---

## ✨ Features

- 🔐 **Session Cookie Auth**: Uses browser `sessionid` cookies encoded in Base64—completely bypassing password login blocks (`BadPassword`) and 2FA security checkpoints.
- ⚡ **100% Reliable Updates**: Dual-api fallback mechanism (Instagram Mobile API + Web API) guarantees bio changes work seamlessly.
- 🔄 **Smart Non-Repeating Selection**: Reads quotes from `bio_lines.json` and ensures the new quote is never identical to your active bio.
- ⏰ **Automated GitHub Actions**: Runs daily via CRON schedule without needing a server or continuous running process.
- 🛡️ **Zero Password Storage**: No passwords saved or sent anywhere.

---

## 🛠️ Prerequisites

- **Python 3.9+** installed on your computer.
- An **Instagram Account**.
- A **GitHub Account** (to host and run automated scheduled workflows).

---

## 🚀 Setup Guide

### Step 1: Clone & Setup Virtual Environment

```bash
git clone https://github.com/your-username/instabiochanger.git
cd instabiochanger

# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
# macOS/Linux:
source .venv/bin/activate
# Windows (PowerShell):
# .venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

---

### Step 2: How to Get Your Instagram `sessionid` Cookie

1. Open [Instagram.com](https://www.instagram.com) in your web browser and make sure you are logged in.
2. Open Developer Tools:
   - **Mac**: `Cmd + Option + I` (or Right-click anywhere → **Inspect**)
   - **Windows/Linux**: `F12` or `Ctrl + Shift + I`
3. Navigate to the **Application** tab (Chrome/Edge) or **Storage** tab (Firefox).
4. In the left sidebar, expand **Cookies** → click `https://www.instagram.com`.
5. Find the row named **`sessionid`**.
6. Double-click the **Value** column and copy the full text string (e.g. `13984265580%3Ayj3QkjCT...`).

> ⚠️ **Important Security Note**: Your `sessionid` gives access to your Instagram account. Never share it publicly or commit it to GitHub repository files!

---

### Step 3: Generate Base64 Session Secret

Run the session generator script:

```bash
python session_generator.py
```

1. When prompted, paste your `sessionid` cookie value.
2. The script will verify the cookie with Instagram and generate a Base64 encoded secret string.
3. The Base64 string will be displayed in the terminal output and saved locally to `session.json` and `session_settings.b64` (both git-ignored).

---

### Step 4: Local Testing

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Edit `.env` to include your Instagram username and the Base64 session string generated in Step 3:

```env
IG_USERNAME=your_instagram_username
IG_SESSION_SETTINGS=eyJ1dWlkcyI6...
```

Run the engine locally to test updating your bio:

```bash
python shuffle_bio.py
```

---

### Step 5: Setup GitHub Actions Automation

To automate bio updates every day:

1. Push this repository to your GitHub account (make sure it's **Private** or ensure secrets are not committed).
2. On GitHub, go to your repository:
   **Settings** ➔ **Secrets and variables** ➔ **Actions**.
3. Click **New repository secret** and add:
   - Name: `IG_USERNAME`
     - Value: `your_instagram_username`
   - Name: `IG_SESSION_SETTINGS`
     - Value: *(Paste the Base64 string generated from `session_generator.py`)*
4. Go to the **Actions** tab in your repository and enable workflows if prompted.
5. You can test it immediately by selecting **Instagram Bio Auto-Shuffler** ➔ **Run workflow**.

---

## 🎨 Customizing Bio Quotes

Edit `bio_lines.json` to customize your quote collection. Quotes are grouped into categories for clean organization:

```json
{
  "Philosophical": [
    "Chasing alignment, not perfection.",
    "The art of unlearning."
  ],
  "Poetic": [
    "Growing in the quiet spaces.",
    "Letting the dust settle."
  ]
}
```

*Note: Instagram bios are limited to 150 characters. Quotes exceeding this length will be automatically truncated.*

---

## 📁 File Structure

```text
.
├── .github/workflows/shuffle.yml  # GitHub Actions schedule workflow
├── bio_lines.json                 # Collection of bio quotes
├── requirements.txt               # Python package dependencies
├── session_generator.py           # Interactive tool to convert sessionid cookie to secret
├── shuffle_bio.py                 # Main bio rotation execution engine
├── .env.example                   # Template for environment variables
└── README.md                      # Documentation
```

---

## 🔒 Security Best Practices

- Do **NOT** commit `.env`, `session.json`, or `*.b64` files. They are automatically included in `.gitignore`.
- Always store sensitive keys strictly in GitHub Secrets.
- If your Instagram session expires or you log out of all browser sessions, re-run `python session_generator.py` and update the `IG_SESSION_SETTINGS` secret in GitHub.
