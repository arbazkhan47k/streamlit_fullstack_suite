# Streamlit FullStack Suite

A single Streamlit project that launches:
1) **Python Automation Hub** — Email, SMS, Calls, LinkedIn/X/Facebook/Instagram/WhatsApp.  
2) **FullStack Tasks UI** — Camera, mic, recording, search, drag-drop, and demo Chat/Image features (client-only).

## 🚀 Run locally

```bash
pip install -r requirements.txt
cp .env.example .env  # then fill values
streamlit run app.py
```

Open the launcher and click either:
- **🐍 Open Python Automation Hub**
- **🌐 Open FullStack Tasks UI**

> Note: Mic/Camera features require HTTPS or localhost + permission in your browser.

## 🔐 Environment variables (.env)

```
# Gmail SMTP
GMAIL_USER=your@gmail.com
GMAIL_PASSWORD=your_app_password

# Twilio (SMS/Calls/WA)
TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_PHONE_NUMBER=+1XXXXXXXXXX
WHATSAPP_PHONE_NUMBER=whatsapp:+14155238886

# LinkedIn
LINKEDIN_ACCESS_TOKEN=
LINKEDIN_PERSON_ID=

# X/Twitter
TWITTER_API_KEY=
TWITTER_API_SECRET=
TWITTER_ACCESS_TOKEN=
TWITTER_ACCESS_TOKEN_SECRET=

# Facebook / Instagram Graph
FACEBOOK_ACCESS_TOKEN=
INSTAGRAM_ACCESS_TOKEN=
```

> Keep `.env` private. Never commit it. Use an app password for Gmail SMTP.

## 🗂 Project structure

```
streamlit_fullstack_suite/
├─ app.py
├─ requirements.txt
├─ .env.example
├─ .gitignore
├─ README.md
└─ static/
   └─ full_stack.html
```

## 🧪 Demo behavior
- FullStack **ChatGPT** and **Image Gen** run in **demo mode** (no keys). They return a mock response and a generated SVG image so everything works without a backend.
- To connect real APIs, replace the demo functions in `static/full_stack.html` with your server endpoints.

## ⬆️ Push to GitHub (CLI)

```bash
cd streamlit_fullstack_suite
git init
git add .
git commit -m "feat: streamlit launcher + automation hub + fullstack demo"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

## 💼 LinkedIn post (copy as caption)

**Title:** I built a unified Automation + FullStack demo in Streamlit! 🚀  
**Body:**  
Just shipped a two-in-one Streamlit project:
- 🐍 **Python Automation Hub** — send Email, SMS, WhatsApp, make Calls, and post to LinkedIn / X / Facebook / Instagram from one screen.
- 🌐 **FullStack Tasks UI** — mic → text, camera snapshot, live stream, video recording & download, a mock search UI, drag‑and‑drop, and demo Chat/Image generation — all client-side.

**Tech:** Streamlit, Python, Twilio, Tweepy, Graph API, HTML/CSS/JS.  
**Repo:** (link)  
**Live:** (optional link)  
#Python #Streamlit #FullStack #Twilio #APIs #Developer #India

**Steps I followed:**
1) Designed a clean launcher with two buttons for the modules.  
2) Wrapped my HTML full‑stack tasks inside Streamlit using `components.html`.  
3) Added `.env`‑driven keys for Email, Twilio, LinkedIn, X, Facebook, Instagram.  
4) Wrote safe fallbacks + clear status messages for every action.  
5) Packaged and pushed to GitHub with a professional README.

## ⚠️ Notes
- Instagram publishing via Graph requires a Business/Creator account and a two‑step container→publish flow; this demo only creates the container.
- For Gmail, create an App Password if you have 2‑step verification.
- For WhatsApp via Twilio, join the sandbox or use a WhatsApp-approved sender.
