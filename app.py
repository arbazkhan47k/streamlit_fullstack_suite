import os
import smtplib
from datetime import datetime
from dotenv import load_dotenv
from twilio.rest import Client
import requests
import tweepy
import streamlit as st
import streamlit.components.v1 as components

# ----------------------
# App bootstrap
# ----------------------
st.set_page_config(page_title="Launcher — Python & FullStack Tasks", layout="wide", page_icon="🚀")
load_dotenv()

# Helpers
def twilio_client():
    sid = os.getenv("TWILIO_ACCOUNT_SID")
    token = os.getenv("TWILIO_AUTH_TOKEN")
    if not sid or not token:
        return None
    try:
        return Client(sid, token)
    except Exception:
        return None

def section_header(title, subtitle=None, icon=""):
    col1, col2 = st.columns([1,3])
    with col1:
        st.markdown(f"### {icon} {title}")
    with col2:
        if subtitle:
            st.markdown(subtitle)

def back_home():
    if st.sidebar.button("🏠 Back to Home", key="back_to_home"):
        st.session_state.page = "home"
        st.rerun()

# ----------------------
# Python Automation Hub (fixed: unique keys for widgets)
# ----------------------
def render_python_task():
    back_home()
    st.title("🤖 Automation Control Hub")
    st.caption("Manage email, SMS, social posts & calls in one place")

    tabs = st.tabs([
        "📧 Send Email", 
        "📩 Send SMS", 
        "📞 Make Call", 
        "💼 LinkedIn", 
        "🐦 X (Twitter)", 
        "📘 Facebook", 
        "📸 Instagram", 
        "💬 WhatsApp"
    ])

    # 1) Email
    with tabs[0]:
        section_header("Send an Email", "Uses Gmail SMTP", "📧")
        email = st.text_input("To Email", key="email_to_input")
        subject = st.text_input("Subject", key="email_subject_input")
        body = st.text_area("Message", key="email_body")
        if st.button("Send Email", key="send_email_btn"):
            try:
                user = os.getenv('GMAIL_USER')
                pwd = os.getenv('GMAIL_PASSWORD')
                if not user or not pwd:
                    st.error("Set GMAIL_USER and GMAIL_PASSWORD in .env")
                else:
                    with smtplib.SMTP('smtp.gmail.com', 587) as server:
                        server.starttls()
                        server.login(user, pwd)
                        server.sendmail(user, email, f"Subject: {subject}\n\n{body}")
                    st.success("✅ Email sent successfully!")
            except Exception as e:
                st.error(f"❌ Error: {e}")

    # 2) SMS
    with tabs[1]:
        section_header("Send SMS", "via Twilio", "📩")
        sms_to = st.text_input("Phone Number (e.g., +91XXXXXXXXXX)", key="sms_to_input")
        sms_body = st.text_area("Message", key="sms_body")
        if st.button("Send SMS", key="send_sms_btn"):
            try:
                client = twilio_client()
                if not client:
                    st.error("Missing/invalid Twilio credentials in .env")
                else:
                    client.messages.create(
                        body=sms_body,
                        from_=os.getenv('TWILIO_PHONE_NUMBER'),
                        to=sms_to
                    )
                    st.success("✅ SMS sent!")
            except Exception as e:
                st.error(f"❌ Error: {e}")

    # 3) Call
    with tabs[2]:
        section_header("Make Phone Call", "Twilio voice demo", "📞")
        call_to = st.text_input("Phone Number to Call", key="call_to_input")
        if st.button("Call Now", key="call_now_btn"):
            try:
                client = twilio_client()
                if not client:
                    st.error("Missing/invalid Twilio credentials in .env")
                else:
                    client.calls.create(
                        to=call_to,
                        from_=os.getenv('TWILIO_PHONE_NUMBER'),
                        url='http://demo.twilio.com/docs/voice.xml'
                    )
                    st.success("✅ Call initiated!")
            except Exception as e:
                st.error(f"❌ Error: {e}")

    # 4) LinkedIn
    with tabs[3]:
        section_header("Post to LinkedIn", "UGC Post API", "💼")
        linkedin_msg = st.text_area("Message", key="linkedin_body")
        if st.button("Post on LinkedIn", key="post_linkedin_btn"):
            try:
                token = os.getenv("LINKEDIN_ACCESS_TOKEN")
                person_id = os.getenv("LINKEDIN_PERSON_ID")
                if not token or not person_id:
                    st.error("Set LINKEDIN_ACCESS_TOKEN and LINKEDIN_PERSON_ID in .env")
                else:
                    headers = {
                        'Authorization': f'Bearer {token}',
                        'X-Restli-Protocol-Version': '2.0.0',
                        'Content-Type': 'application/json'
                    }
                    payload = {
                        "author": f"urn:li:person:{person_id}",
                        "lifecycleState": "PUBLISHED",
                        "specificContent": {
                            "com.linkedin.ugc.ShareContent": {
                                "shareCommentary": {"text": linkedin_msg},
                                "shareMediaCategory": "NONE"
                            }
                        },
                        "visibility": {
                            "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
                        }
                    }
                    response = requests.post('https://api.linkedin.com/v2/ugcPosts', headers=headers, json=payload)
                    if response.status_code in (200,201):
                        st.success("✅ Posted on LinkedIn!")
                    else:
                        st.error(f"❌ {response.status_code}: {response.text}")
            except Exception as e:
                st.error(f"❌ Error: {e}")

    # 5) X/Twitter
    with tabs[4]:
        section_header("Post a Tweet", "Tweepy OAuth 1.0a", "🐦")
        tweet = st.text_area("Tweet Content", key="twitter_body")
        if st.button("Post Tweet", key="post_tweet_btn"):
            try:
                api_key = os.getenv("TWITTER_API_KEY")
                api_secret = os.getenv("TWITTER_API_SECRET")
                access = os.getenv("TWITTER_ACCESS_TOKEN")
                access_secret = os.getenv("TWITTER_ACCESS_TOKEN_SECRET")
                if not all([api_key, api_secret, access, access_secret]):
                    st.error("Set all Twitter (X) keys in .env")
                else:
                    auth = tweepy.OAuth1UserHandler(api_key, api_secret, access, access_secret)
                    api = tweepy.API(auth)
                    api.update_status(tweet)
                    st.success("✅ Tweet posted!")
            except Exception as e:
                st.error(f"❌ Error: {e}")

    # 6) Facebook
    with tabs[5]:
        section_header("Facebook Post", "Graph API /me/feed", "📘")
        fb_msg = st.text_area("Facebook Message", key="facebook_body")
        if st.button("Post on Facebook", key="post_facebook_btn"):
            try:
                token = os.getenv('FACEBOOK_ACCESS_TOKEN')
                if not token:
                    st.error("Set FACEBOOK_ACCESS_TOKEN in .env")
                else:
                    payload = {'message': fb_msg,'access_token': token}
                    r = requests.post("https://graph.facebook.com/me/feed", data=payload)
                    if r.status_code in (200,201):
                        st.success("✅ Posted on Facebook!")
                    else:
                        st.error(f"❌ {r.status_code}: {r.text}")
            except Exception as e:
                st.error(f"❌ Error: {e}")

    # 7) Instagram
    with tabs[6]:
        section_header("Instagram Post", "Graph API (Business/Creator)", "📸")
        image_url = st.text_input("Image URL", key="instagram_image_url")
        caption = st.text_area("Caption", key="instagram_caption")
        if st.button("Post on Instagram", key="post_instagram_btn"):
            try:
                token = os.getenv('INSTAGRAM_ACCESS_TOKEN')
                if not token:
                    st.error("Set INSTAGRAM_ACCESS_TOKEN in .env (business/creator account via FB)")
                else:
                    post_url = f"https://graph.facebook.com/v12.0/me/media"
                    payload = {'image_url': image_url, 'caption': caption, 'access_token': token}
                    r = requests.post(post_url, data=payload)
                    if r.status_code in (200,201):
                        st.success("✅ Instagram post created (container)!")
                    else:
                        st.error(f"❌ {r.status_code}: {r.text}")
            except Exception as e:
                st.error(f"❌ Error: {e}")

    # 8) WhatsApp via Twilio
    with tabs[7]:
        section_header("Send WhatsApp Message", "Twilio Sandbox / WhatsApp", "💬")
        wa_to = st.text_input("Recipient WhatsApp Number (e.g. +91XXXXXXXXXX)", key="whatsapp_to_input")
        wa_msg = st.text_area("Message", key="whatsapp_body")
        if st.button("Send WhatsApp", key="send_whatsapp_btn"):
            try:
                client = twilio_client()
                if not client:
                    st.error("Missing/invalid Twilio credentials in .env")
                else:
                    from_wa = os.getenv('WHATSAPP_PHONE_NUMBER')
                    if not from_wa or not from_wa.startswith("whatsapp:"):
                        st.info("Tip: set WHATSAPP_PHONE_NUMBER like whatsapp:+14155238886")
                    message = client.messages.create(
                        body=wa_msg,
                        from_=from_wa,
                        to=f"whatsapp:{wa_to.replace('whatsapp:','')}"
                    )
                    st.success("✅ WhatsApp message sent!")
            except Exception as e:
                st.error(f"❌ Error: {e}")

    st.markdown(f"<hr><center>Made with ❤️ by Arbaz Khan — {datetime.now().year}</center>", unsafe_allow_html=True)


# ----------------------
# Full Stack Tasks (embed the HTML/JS UI)
# ----------------------
def render_fullstack_task():
    back_home()
    st.title("🧩 FullStack Tasks — Embedded UI")
    st.caption("All tasks run inside this Streamlit app via an embedded HTML UI.")
    html_path = os.path.join(os.path.dirname(__file__), "static", "full_stack.html")
    try:
        with open(html_path, "r", encoding="utf-8") as f:
            html_str = f.read()
        components.html(html_str, height=1400, scrolling=True)
    except Exception as e:
        st.error(f"Could not load full_stack.html: {e}")


# ----------------------
# Home Launcher
# ----------------------
if "page" not in st.session_state:
    st.session_state.page = "home"

if st.session_state.page == "home":
    st.title("🚀 Project Launcher")
    st.write("Pick a module to open:")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🐍 Open Python Automation Hub", use_container_width=True, key="open_python_btn"):
            st.session_state.page = "python"
            st.rerun()
    with c2:
        if st.button("🌐 Open FullStack Tasks UI", use_container_width=True, key="open_fullstack_btn"):
            st.session_state.page = "fullstack"
            st.rerun()

    st.markdown("---")
    st.subheader("Quick Setup")
    st.markdown(
        """
        1. Create a `.env` file (or edit `.env.example`) with your keys.
        2. Install dependencies: `pip install -r requirements.txt`  
        3. Run: `streamlit run app.py`
        """
    )

elif st.session_state.page == "python":
    render_python_task()

elif st.session_state.page == "fullstack":
    render_fullstack_task()
