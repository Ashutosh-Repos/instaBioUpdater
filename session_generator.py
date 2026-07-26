#!/usr/bin/env python3
"""
Session Generator for Instagram Bio Auto-Shuffler
--------------------------------------------------
Generates a session secret from your browser's sessionid cookie.

How to use:
  1. Log into instagram.com in your browser
  2. Copy the 'sessionid' cookie value (see README for instructions)
  3. Run this script and paste it when prompted
  4. Copy the output Base64 string into GitHub Secrets as IG_SESSION_SETTINGS
"""

import os
import json
import base64
import urllib.parse

# pyrefly: ignore [missing-import]
# type: ignore
from instagrapi import Client
# pyrefly: ignore [missing-import]
# type: ignore
from dotenv import load_dotenv

load_dotenv()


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


def clean_sessionid(raw_sessionid):
    """Cleans pasted sessionid string by stripping quotes, whitespace, and 'sessionid=' prefix."""
    if not raw_sessionid:
        return ""
    s = raw_sessionid.strip().strip('"').strip("'")
    if s.startswith("sessionid="):
        s = s[len("sessionid="):].strip()
    return urllib.parse.unquote(s)


def generate_session():
    print("=" * 60)
    print(" 🚀 Instagram Session Generator")
    print("=" * 60)

    cl = Client()

    # Optional Proxy
    proxy = os.getenv("IG_PROXY")
    if proxy:
        print(f"🌐 Using proxy: {mask_proxy_url(proxy)}")
        cl.set_proxy(proxy)

    # Get sessionid from user
    print("\nPaste your Instagram 'sessionid' cookie from your browser.")
    print("(See README.md for how to find it)\n")
    raw_id = input("sessionid: ")
    sessionid = clean_sessionid(raw_id)

    if not sessionid:
        print("❌ Error: sessionid cannot be empty.")
        return

    # Inject into instagrapi client
    try:
        print("\n🔑 Authenticating via session cookie...")
        user_id = sessionid.split("%3A")[0] if "%3A" in sessionid else sessionid.split(":")[0]

        settings_dict = {
            "authorization": "",
            "user_id": str(user_id),
            "cookies": {
                "sessionid": sessionid,
                "ds_user_id": str(user_id),
                "csrftoken": "missing"
            }
        }
        cl.set_settings(settings_dict)

        try:
            user_info = cl.account_info()
            cl.username = user_info.username
            print(f"✅ Verified! Logged in as '@{cl.username}'")
        except Exception:
            print("✅ Session cookie applied!")

    except Exception as e:
        print(f"❌ Failed ({type(e).__name__}): {e}")
        return

    # Save session
    settings = cl.get_settings()
    session_file = "session.json"
    b64_file = "session_settings.b64"

    old_umask = os.umask(0o077)
    try:
        with open(session_file, "w") as f:
            json.dump(settings, f, indent=2)
        os.chmod(session_file, 0o600)
        print(f"📄 Saved session to '{session_file}' (chmod 0600)")

        settings_json = json.dumps(settings)
        b64_secret = base64.b64encode(settings_json.encode("utf-8")).decode("utf-8")

        with open(b64_file, "w") as f:
            f.write(b64_secret)
        os.chmod(b64_file, 0o600)
    finally:
        os.umask(old_umask)

    print("\n" + "=" * 60)
    print(" 🎉 YOUR GITHUB SECRET IS READY!")
    print("=" * 60)
    print("Add this to GitHub → Settings → Secrets → Actions:")
    print("   Secret Name: IG_SESSION_SETTINGS\n")
    print("---------- START ----------")
    print(b64_secret)
    print("----------- END -----------\n")
    print(f"💡 Also saved to '{b64_file}' — do NOT commit this file!")


if __name__ == "__main__":
    generate_session()
