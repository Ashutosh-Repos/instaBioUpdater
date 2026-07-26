#!/usr/bin/env python3
"""
Instagram Bio Auto-Shuffler Core Engine
---------------------------------------
Rotates your Instagram biography daily using a pre-authenticated session cookie.

Authentication:
  1. IG_SESSION_SETTINGS env var (Base64 — for GitHub Actions)
  2. Local session.json file (for local runs)

Generate either one by running: python session_generator.py
"""

import os
import json
import random
import base64
import time
import sys

# pyrefly: ignore [missing-import]
# type: ignore
import requests
# pyrefly: ignore [missing-import]
# type: ignore
from instagrapi import Client
# pyrefly: ignore [missing-import]
# type: ignore
from instagrapi.exceptions import ClientLoginRequired
# pyrefly: ignore [missing-import]
# type: ignore
from dotenv import load_dotenv

load_dotenv()

# ─────────────────────────────────────────────
#  Helpers
# ─────────────────────────────────────────────

def mask_proxy_url(proxy_url):
    """Masks credentials in proxy URL to prevent leaking passwords in logs."""
    if not proxy_url or "@" not in proxy_url:
        return proxy_url
    try:
        protocol_part, auth_host = proxy_url.split("://", 1) if "://" in proxy_url else ("", proxy_url)
        auth, host = auth_host.split("@", 1)
        user = auth.split(":")[0] if ":" in auth else auth
        return f"{protocol_part}://{user}:****@{host}" if protocol_part else f"{user}:****@{host}"
    except Exception:
        return "http://****:****@proxy"


def sanitize_log_output(text):
    """Redacts sessionid or secret tokens if present in exception messages or logs."""
    if not text:
        return ""
    text_str = str(text)
    session_b64 = os.getenv("IG_SESSION_SETTINGS")
    if session_b64 and len(session_b64) > 10:
        text_str = text_str.replace(session_b64, "[REDACTED_SESSION_SECRET]")
    return text_str


def load_bio_quotes(json_filepath="bio_lines.json"):
    """Loads all bio quotes from bio_lines.json with validation."""
    default_quotes = [
        "At war with my own gravity.",
        "Quiet riots in the mind.",
        "The civil war of a quiet soul.",
        "Writing a truce on my own skin.",
        "Softly protesting my own design.",
        "Wrestling the anchor to find the sea.",
        "An elegant collision of thoughts.",
        "Chasing alignment, not perfection.",
        "The art of unlearning.",
        "Finding harmony in the friction."
    ]

    if not os.path.exists(json_filepath):
        return default_quotes

    try:
        with open(json_filepath, "r") as f:
            data = json.load(f)

        quotes = []
        if isinstance(data, dict):
            for category, lines in data.items():
                if isinstance(lines, list):
                    quotes.extend(lines)
        elif isinstance(data, list):
            quotes = data

        # Filter and enforce Instagram 150-char bio limit
        clean_quotes = []
        for q in quotes:
            if isinstance(q, str) and q.strip():
                clean_q = q.strip()
                if len(clean_q) > 150:
                    print(f"⚠️ Warning: Quote \"{clean_q[:30]}...\" exceeds 150-char limit ({len(clean_q)} chars). Truncating.")
                    clean_q = clean_q[:147] + "..."
                clean_quotes.append(clean_q)

        return list(set(clean_quotes)) if clean_quotes else default_quotes
    except Exception as e:
        print(f"⚠️ Error reading {json_filepath} ({type(e).__name__}). Using default quotes.")
        return default_quotes


# ─────────────────────────────────────────────
#  Session-Based Authentication
# ─────────────────────────────────────────────

def init_client():
    """Initializes instagrapi Client from session cookie (no password login)."""
    cl = Client()

    # Optional proxy
    proxy = os.getenv("IG_PROXY")
    if proxy:
        print(f"🌐 Setting up proxy: {mask_proxy_url(proxy)}")
        cl.set_proxy(proxy)

    session_b64 = os.getenv("IG_SESSION_SETTINGS")
    session_file = "session.json"
    username = os.getenv("IG_USERNAME", "").lstrip("@").strip()

    # 1. Load session from Base64 or JSON env var (GitHub Actions)
    if session_b64:
        settings_dict = None
        # Try raw JSON parse first
        try:
            settings_dict = json.loads(session_b64.strip())
            print("🔑 Found IG_SESSION_SETTINGS (raw JSON format).")
        except Exception:
            pass

        # If not raw JSON, try Base64 decoding
        if not settings_dict:
            try:
                print("🔑 Found IG_SESSION_SETTINGS. Decoding Base64 session...")
                clean_b64 = session_b64.strip().strip('"').strip("'").replace("\n", "").replace("\r", "").replace(" ", "")
                missing_padding = len(clean_b64) % 4
                if missing_padding:
                    clean_b64 += '=' * (4 - missing_padding)
                
                settings_dict = json.loads(base64.b64decode(clean_b64).decode("utf-8"))
            except Exception:
                pass

        # If neither JSON nor Base64, check if it's a raw sessionid cookie string
        if not settings_dict:
            raw_cookie = session_b64.strip().strip('"').strip("'")
            if ":" in raw_cookie or "%3A" in raw_cookie or len(raw_cookie) > 20:
                print("🔑 Found IG_SESSION_SETTINGS (raw sessionid cookie string).")
                user_id = raw_cookie.split("%3A")[0] if "%3A" in raw_cookie else raw_cookie.split(":")[0]
                settings_dict = {
                    "authorization": "",
                    "user_id": str(user_id),
                    "cookies": {
                        "sessionid": raw_cookie,
                        "ds_user_id": str(user_id),
                        "csrftoken": "missing"
                    }
                }
            else:
                raise ValueError("❌ Invalid IG_SESSION_SETTINGS format. Must be a Base64 string, JSON, or raw sessionid cookie.")

        cl.set_settings(settings_dict)
        print("✅ Session settings injected.")

    # 2. Load from local session.json
    elif os.path.exists(session_file):
        try:
            print("📄 Loading local 'session.json'...")
            cl.load_settings(session_file)
            print("✅ Local session loaded.")
        except Exception as e:
            raise ValueError(f"❌ Failed to load session.json ({type(e).__name__}): {e}")

    else:
        raise ValueError(
            "❌ No session found!\n"
            "   Run `python session_generator.py` first to generate a session cookie.\n"
            "   Then set IG_SESSION_SETTINGS in GitHub Secrets or keep session.json locally."
        )

    # 3. Verify / set username
    if username:
        cl.username = username

    try:
        cl.get_timeline_feed()
    except Exception:
        pass

    try:
        user_info = cl.account_info()
        cl.username = user_info.username
    except Exception:
        if not cl.username:
            cl.username = "user"

    print(f"✅ Session authenticated! Operating as '@{cl.username}'")
    return cl


# ─────────────────────────────────────────────
#  Bio Update via Instagram Web API
# ─────────────────────────────────────────────

def update_bio_via_web_api(sessionid, username, new_bio, first_name=""):
    """Updates bio via Instagram Web API (reliable for session-cookie auth)."""
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "X-IG-App-ID": "936619743392459",
        "X-Requested-With": "XMLHttpRequest",
        "Referer": "https://www.instagram.com/accounts/edit/"
    })
    session.cookies.set("sessionid", sessionid, domain=".instagram.com")

    # Step 1: GET accounts/edit page to establish valid session & receive csrftoken cookie
    try:
        session.get("https://www.instagram.com/accounts/edit/")
    except Exception:
        pass

    # Step 2: Extract csrftoken cookie
    csrftoken = session.cookies.get("csrftoken")
    if not csrftoken:
        # Fallback: try web_profile_info
        try:
            resp = session.get(f"https://www.instagram.com/api/v1/users/web_profile_info/?username={username}")
            csrftoken = session.cookies.get("csrftoken")
            if resp.status_code == 200 and not first_name:
                first_name = resp.json().get("data", {}).get("user", {}).get("full_name", "")
        except Exception:
            pass

    if csrftoken:
        session.headers["X-CSRFToken"] = csrftoken
    else:
        print("⚠️ Warning: csrftoken cookie not found before POST request.")

    # Step 3: POST biography update
    payload = {
        "first_name": first_name,
        "username": username,
        "biography": new_bio,
        "external_url": "",
        "chaining_enabled": "on"
    }

    res = session.post("https://www.instagram.com/api/v1/web/accounts/edit/", data=payload)
    if res.status_code == 200 and '"status":"ok"' in res.text:
        return True
    raise Exception(f"Web API returned HTTP {res.status_code}: {res.text}")


# ─────────────────────────────────────────────
#  Main Engine
# ─────────────────────────────────────────────

def shuffle_bio():
    """Pick a random quote and update your Instagram biography."""
    print("=" * 60)
    print(" 🌿 Instagram Bio Auto-Shuffler")
    print("=" * 60)

    quotes = load_bio_quotes()
    if not quotes:
        print("❌ No bio quotes found.")
        sys.exit(1)

    try:
        cl = init_client()
    except Exception as e:
        print(f"\n❌ Authentication Failed: {e}")
        sys.exit(1)

    max_retries = 3
    for attempt in range(1, max_retries + 1):
        try:
            # Fetch current bio to avoid repeating it
            current_bio = ""
            try:
                current_bio = cl.account_info().biography.strip()
                print(f"📌 Current Bio: \"{current_bio}\"")
            except Exception:
                pass

            available_quotes = [q for q in quotes if q.strip() != current_bio]
            if not available_quotes:
                available_quotes = quotes

            selected_quote = random.choice(available_quotes)
            print(f"🎯 New Bio: \"{selected_quote}\"")
            print("📝 Updating Instagram biography...")

            # Try mobile API first, fallback to Web API
            try:
                cl.account_set_biography(selected_quote)
            except Exception:
                sessionid = cl.private.cookies.get("sessionid")
                username = cl.username or os.getenv("IG_USERNAME", "").lstrip("@").strip()
                if sessionid:
                    update_bio_via_web_api(sessionid, username, selected_quote)
                else:
                    raise

            print("🎉 SUCCESS! Biography updated!")
            return

        except Exception as e:
            safe_err = sanitize_log_output(e)
            print(f"⚠️ Attempt {attempt}/{max_retries} failed ({type(e).__name__}): {safe_err}")
            if attempt < max_retries:
                sleep_time = attempt * 3
                print(f"⏱️ Retrying in {sleep_time}s...")
                time.sleep(sleep_time)
            else:
                print("\n❌ All attempts failed.")
                sys.exit(1)


if __name__ == "__main__":
    shuffle_bio()
