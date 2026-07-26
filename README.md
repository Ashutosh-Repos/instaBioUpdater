# 🌿 Instagram Bio Auto-Shuffler

Automated daily Instagram bio rotator powered by Python & GitHub Actions. Automatically updates your Instagram bio quote every day from a customizable library — 100% free, serverless, and passwordless.

---

## ✨ Why This Project?

Most Instagram automation tools require saving your raw account password, which triggers instant security blocks, 2FA errors, or IP bans (`BadPassword`). 

**This Auto-Shuffler is different**:
- 🔐 **Passwordless & 2FA Safe**: Uses pre-authenticated browser session cookies (`sessionid`) converted into an encrypted secret. No passwords are stored or transmitted anywhere.
- ⚡ **Dual API Engine**: Built with fallback logic (Mobile API + Web API with dynamic CSRF token acquisition) for 100% reliable bio updates.
- 🔄 **Smart Rotation**: Ensures your new bio is never identical to your current bio.
- ⏰ **100% Automated**: Runs on a daily schedule using GitHub Actions.

---

## 🚀 Complete Step-by-Step Setup Guide

Follow this guide to deploy your own automated bio shuffler in under 5 minutes.

---

### Step 1: Fork This Repository

1. Click the **Fork** button at the top-right of this GitHub page.
2. Select your account and click **Create fork**.
3. *(Recommended)* Set your repository visibility to **Private** under **Settings** ➔ **General** ➔ **Change repository visibility**.

---

### Step 2: Get Your Instagram `sessionid` Cookie

1. Open [Instagram.com](https://www.instagram.com) in your web browser and ensure you are logged in.
2. Open Developer Tools:
   - **macOS**: Press `Cmd + Option + I` (or Right-click anywhere ➔ **Inspect**).
   - **Windows**: Press `F12` or `Ctrl + Shift + I`.
3. Open the storage section:
   - **Chrome / Edge / Brave**: Click the **Application** tab ➔ expand **Cookies** ➔ click `https://www.instagram.com`.
   - **Firefox**: Click the **Storage** tab ➔ expand **Cookies** ➔ click `https://www.instagram.com`.
   - **Safari**: Open **Storage** tab ➔ **Cookies** ➔ `instagram.com`.
4. Locate the row named **`sessionid`**.
5. Double-click the **Value** column and copy the full string (e.g., `13984265580%3Ayj3QkjCT...`).

> ⚠️ **Security Warning**: Your `sessionid` gives access to your Instagram account. Never share it publicly or commit it into code files.

---

### Step 3: Generate Your Base64 Session Secret

You can generate the Base64 session string either **locally on your machine** or using Python.

#### Option A: Run Locally via Python

1. Open Terminal (macOS) or Command Prompt / PowerShell (Windows).
2. Clone your repository and install dependencies:

   **macOS / Linux**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/instaBioUpdater.git
   cd instaBioUpdater
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

   **Windows (PowerShell)**:
   ```powershell
   git clone https://github.com/YOUR_USERNAME/instaBioUpdater.git
   cd instaBioUpdater
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. Run the session generator tool:
   ```bash
   python session_generator.py
   ```
4. Paste your `sessionid` cookie value when prompted.
5. Copy the generated single-line Base64 secret output.

---

### Step 4: Configure GitHub Repository Secrets

1. Go to your repository on GitHub.
2. Navigate to: **Settings** ➔ **Secrets and variables** (in left sidebar) ➔ **Actions**.
3. Click **New repository secret** and add two secrets:

| Secret Name | Value |
|-------------|-------|
| `IG_USERNAME` | Your Instagram username (e.g. `your_username`) |
| `IG_SESSION_SETTINGS` | Paste the Base64 secret string generated in Step 3 |

---

### Step 5: Test & Enable GitHub Actions

1. Click the **Actions** tab at the top of your GitHub repository.
2. On the left menu under *All workflows*, click **Instagram Bio Auto-Shuffler**.
3. Click **Run workflow** ➔ **Run workflow** (green button).
4. Watch the run complete with a green checkmark! 🎉 Check your Instagram profile to see your updated bio.

---

## ⏰ Customizing the Schedule

By default, the shuffler runs every day at **09:00 UTC (2:30 PM IST)**. 

To change how often or when your bio updates, edit `.github/workflows/shuffle.yml` on line 6:

```yaml
on:
  schedule:
    - cron: '0 9 * * *'  # Change this CRON schedule
```

### Popular CRON Schedule Examples:

| Frequency | CRON Expression | Notes |
|-----------|-----------------|-------|
| **Once a day at 2:30 PM IST** | `'0 9 * * *'` | Default (09:00 UTC) |
| **Once a day at 9:00 AM IST** | `'30 3 * * *'` | 03:30 UTC |
| **Once a day at 9:00 PM IST** | `'30 15 * * *'` | 15:30 UTC |
| **Twice a day (Every 12 hours)** | `'0 */12 * * *'` | Runs every 12 hours |
| **Every 6 hours (4x daily)** | `'0 */6 * * *'` | Runs every 6 hours |

---

## 🎨 Customizing Bio Quotes

All quotes are stored cleanly in `bio_lines.json`. You can add, edit, or categorize quotes as you like:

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

*Note: Instagram bios have a limit of 150 characters. Quotes exceeding 150 characters will be automatically truncated safely.*

---

## 📁 Repository Structure

```text
.
├── .github/workflows/shuffle.yml  # GitHub Actions schedule configuration
├── bio_lines.json                 # Quotes database (grouped by category)
├── requirements.txt               # Dependencies (instagrapi, requests, python-dotenv)
├── session_generator.py           # Helper script to convert sessionid cookie to secret
├── shuffle_bio.py                 # Core bio rotator engine
├── .env.example                   # Local environment variable template
├── .gitignore                     # Protection file (blocks .env, session.json, *.b64)
└── README.md                      # Complete documentation
```

---

## 🛡️ Security & Privacy

- **No Passwords**: This project does NOT store or request your Instagram password.
- **Git Protection**: `.env`, `session.json`, and `*.b64` are listed in `.gitignore` to prevent accidental credential commits.
- **Encrypted Secrets**: GitHub Repository Secrets are encrypted using libsodium hardware-level encryption and masked in build logs.
- **Sanitized Logging**: Built-in log sanitization redacts sensitive cookies or tokens from error outputs.

---

## ❓ FAQ & Troubleshooting

<details>
<summary><b>Q: How long does a session cookie last?</b></summary>
Instagram session cookies typically remain valid for several months. If your workflow eventually fails due to an expired session, simply grab a fresh <code>sessionid</code> from your browser, re-run <code>session_generator.py</code>, and update your <code>IG_SESSION_SETTINGS</code> secret in GitHub.
</details>

<details>
<summary><b>Q: Will updating the README trigger the workflow?</b></summary>
No. The workflow only runs on the scheduled CRON timer or when you manually click "Run workflow".
</details>

<details>
<summary><b>Q: Can I run this locally without GitHub Actions?</b></summary>
Yes! Copy <code>.env.example</code> to <code>.env</code>, add your <code>IG_USERNAME</code> and <code>IG_SESSION_SETTINGS</code>, then run <code>python shuffle_bio.py</code>.
</details>
