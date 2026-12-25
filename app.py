import streamlit as st
import re
import ipaddress
from urllib.parse import urlparse

st.set_page_config(
    page_title="AI Cyber Guardian",
    page_icon="🛡️",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background-color: #F1F5FF;
}
h1 {
    color: #344B83;
    text-align: center;
}
.subtitle {
    text-align: center;
    color: #68799E;
    font-size: 17px;
}
.stButton button {
    background-color: #6279D9;
    color: white;
    border-radius: 12px;
    border: none;
    height: 45px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ AI Cyber Guardian")

st.markdown(
    '<p class="subtitle">Smart Fake & Real Link Detector</p>',
    unsafe_allow_html=True
)

st.write("---")

st.subheader("🔍 URL Security Scanner")

st.write("Enter a link below to check for suspicious signs.")

url = st.text_input(
    "Website URL",
    placeholder="https://example.com"
)

def check_url(link):

    warnings = []

    if not link.startswith(("http://", "https://")):
        link = "https://" + link

    parsed = urlparse(link)
    domain = parsed.hostname

    if not domain:
        return "Invalid URL", ["The URL format is invalid."]

    if parsed.scheme != "https":
        warnings.append("The link does not use HTTPS.")

    if "@" in link:
        warnings.append("The URL contains an @ symbol.")

    if len(link) > 100:
        warnings.append("The URL is unusually long.")

    if re.search(r"[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+", domain):
        warnings.append("The website uses an IP address.")

    if "xn--" in domain:
        warnings.append("The domain contains encoded characters.")

    if domain.count(".") >= 4:
        warnings.append("The domain has many subdomains.")

    suspicious_words = [
        "login", "verify", "password",
        "account", "secure", "free",
        "update", "banking"
    ]

    for word in suspicious_words:
        if word in link.lower():
            warnings.append(
                f"The URL contains a suspicious keyword: {word}"
            )

    shorteners = [
        "bit.ly", "tinyurl.com",
        "t.co", "shorturl.at"
    ]

    if any(s in domain for s in shorteners):
        warnings.append("The link uses a URL shortening service.")

    if warnings:
        return "Suspicious signs detected", warnings

    return "No obvious warning detected", []


if st.button("🔎 Scan URL"):

    if not url.strip():

        st.warning("Please enter a website URL.")

    else:

        result, warnings = check_url(url.strip())

        st.subheader("Scan Results")

        if warnings:

            st.error("⚠️ " + result)

            for warning in warnings:
                st.write("• " + warning)

            st.info(
                "Avoid entering personal information "
                "until the link is independently verified."
            )

        else:

            st.success("✅ " + result)

            st.write(
                "No obvious suspicious indicators were found. "
                "This does not guarantee that the website is safe."
            )

st.write("---")

st.caption(
    "AI Cyber Guardian | Educational URL Security Scanner"
)
