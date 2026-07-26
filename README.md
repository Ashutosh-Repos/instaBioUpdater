# 🌿 Instagram Bio Auto-Shuffler

Automated daily Instagram bio rotator powered by Python & GitHub Actions. Automatically updates your Instagram bio quote every day from a customizable library — 100% free, serverless, and passwordless.

---

## ✨ Why This Project?

Most Instagram automation tools require saving your raw account password, which triggers instant security blocks, 2FA errors, or IP bans (`BadPassword`). 

**This Auto-Shuffler is different**:
- 🔐 **Passwordless & 2FA Safe**: Uses pre-authenticated browser session cookies (`sessionid`) converted into an encrypted secret. No passwords are stored or transmitted anywhere.
- ⚡ **Dual API Engine**: Built with fallback logic (Mobile API + Web API with dynamic CSRF token acquisition) for 100% reliable bio updates.
- 📱 **100% Mobile Compatible**: Can be set up completely from a mobile phone (Android / iOS) without needing a laptop or running Python locally!
- 🔄 **Smart Rotation**: Ensures your new bio is never identical to your current bio.
- ⏰ **100% Automated**: Runs on a daily schedule using GitHub Actions.

---

## 🚀 Step-by-Step Setup Guide

Choose your preferred setup method:
- **[Method A: Desktop Setup (Mac / Windows / Linux)](#-method-a-desktop-setup-computer)**
- **[Method B: Mobile Setup (Android & iOS — No Computer Required!)](#-method-b-mobile-setup-phone-only--no-computer-needed)**

---

## 💻 Method A: Desktop Setup (Computer)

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

---

### Step 3: Generate Base64 Secret

Run the interactive session generator tool locally:

**macOS / Linux**:
```bash
git clone https://github.com/YOUR_USERNAME/instaBioUpdater.git
cd instaBioUpdater
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python session_generator.py
```

**Windows (PowerShell)**:
```powershell
git clone https://github.com/YOUR_USERNAME/instaBioUpdater.git
cd instaBioUpdater
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python session_generator.py
```

Paste your `sessionid` cookie when prompted, and copy the Base64 output.

---

### Step 4: Configure GitHub Secrets

1. On your GitHub repo, go to **Settings** ➔ **Secrets and variables** ➔ **Actions**.
2. Click **New repository secret** and add:

| Secret Name | Value |
|-------------|-------|
| `IG_USERNAME` | Your Instagram username (e.g. `your_username`) |
| `IG_SESSION_SETTINGS` | Paste the Base64 secret string from Step 3 |

---

### Step 5: Run Workflow

1. Go to the **Actions** tab on GitHub.
2. Click **Instagram Bio Auto-Shuffler** ➔ **Run workflow** ➔ **Run workflow**.

---

## 📱 Method B: Mobile Setup (Phone Only — No Computer Needed!)

Yes! You can complete the entire setup using **only your smartphone** (Android or iPhone) without running any code or installing Python.

### Step 1: Fork the Repository on Mobile

1. Open [GitHub.com](https://github.com) in Chrome or Safari on your phone.
2. Log into your GitHub account.
3. Open this repository page and tap **Fork** at the top ➔ tap **Create fork**.

---

### Step 2: Extract Your `sessionid` Cookie on Mobile

#### On Android:
1. Download **Kiwi Browser** or **Yandex Browser** from Google Play Store (these browsers support Chrome extensions and DevTools on mobile).
2. Install the **Cookie Editor** extension from Chrome Web Store in Kiwi Browser.
3. Open `instagram.com` in Kiwi Browser and log into your account.
4. Tap Kiwi's 3-dot menu ➔ tap **Cookie Editor** ➔ find `sessionid` ➔ copy its Value string.

#### On iPhone / iPad:
1. Open Safari or Chrome on your phone, log into `instagram.com`.
2. Use a mobile browser developer tool / extension (such as *Inspect Browser* or *Web Inspector* on iOS App Store) to copy the `sessionid` cookie value.

---

### Step 3: Add Secret Directly on GitHub Mobile (Ultra Simple!)

🎉 **No Python or JSON Formatting Needed!**: Our code engine (`shuffle_bio.py`) automatically accepts your raw `sessionid` cookie string directly!

1. Open your forked repo in your phone's web browser.
2. Enable **Desktop site** mode in your phone browser settings.
3. Tap **Settings** ➔ **Secrets and variables** ➔ **Actions**.
4. Tap **New repository secret** and add two Secrets:

| Secret Name | Value |
|-------------|-------|
| `IG_USERNAME` | Your Instagram username (e.g. `your_username`) |
| `IG_SESSION_SETTINGS` | **Paste your copied `sessionid` cookie string directly!** *(e.g. `13984265580%3Ayj3Q...`)* |

---

### Step 4: Trigger Workflow on Mobile

1. Tap the **Actions** tab at the top of your GitHub repo page.
2. Select **Instagram Bio Auto-Shuffler**.
3. Tap **Run workflow** ➔ **Run workflow**.

🎉 Done! GitHub Actions will now automatically update your Instagram bio every day on schedule!

---

## ⏰ Customizing the Schedule

By default, the shuffler runs every day at **09:00 UTC (2:30 PM IST)**. 

To change the schedule, edit `.github/workflows/shuffle.yml` line 6:

```yaml
on:
  schedule:
    - cron: '0 9 * * *'  # Change CRON schedule
```

### CRON Schedule Cheat Sheet:

| Frequency | CRON Expression | Notes |
|-----------|-----------------|-------|
| **Once a day at 2:30 PM IST** | `'0 9 * * *'` | Default (09:00 UTC) |
| **Once a day at 9:00 AM IST** | `'30 3 * * *'` | 03:30 UTC |
| **Once a day at 9:00 PM IST** | `'30 15 * * *'` | 15:30 UTC |
| **Twice a day (Every 12 hours)** | `'0 */12 * * *'` | Every 12 hours |
| **Every 6 hours (4x daily)** | `'0 */6 * * *'` | Every 6 hours |

---

## 🎨 Customizing Bio Quotes

All quotes are stored cleanly in `bio_lines.json`. You can edit this file directly on GitHub or locally:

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
Instagram session cookies typically remain valid for several months. If your workflow eventually fails due to an expired session, simply grab a fresh <code>sessionid</code> from your browser, update your <code>IG_SESSION_SETTINGS</code> secret in GitHub.
</details>

<details>
<summary><b>Q: Will updating the README trigger the workflow?</b></summary>
No. The workflow only runs on the scheduled CRON timer or when you manually click "Run workflow".
</details>

<details>
<summary><b>Q: Can I run this locally without GitHub Actions?</b></summary>
Yes! Copy <code>.env.example</code> to <code>.env</code>, add your <code>IG_USERNAME</code> and <code>IG_SESSION_SETTINGS</code>, then run <code>python shuffle_bio.py</code>.
</details>

---

## 💬 Found an Issue, Need Help, or Want to Report Something?

If you encounter any problems while setting up or using this repository, discover a bug, or have ideas for new features:

- 🐛 **Raise an Issue**: Click on the **[Issues](../../issues)** tab at the top of this repository and open a new issue. Please include details of any error messages you see!
- 📩 **Contact & Support**: Reach out directly to the maintainer on Instagram: **[@online_code_lab](https://www.instagram.com/online_code_lab/)**.
- 🔒 **Security Reports**: If you find any potential security or vulnerability issue, please report it via GitHub Issues or contact us immediately.
- ⭐ **Contributions**: Feel free to submit a Pull Request (PR) if you want to add new quote categories or features!
