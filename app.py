import streamlit as st
import pickle
from utils import clean_text

# -------------------------------
# PAGE CONFIG (TITLE + ICON)
# -------------------------------
st.set_page_config(
    page_title="Email Spam Detector",
    page_icon="📧",
    layout="centered"
)

# -------------------------------
# HEADER SECTION
# -------------------------------
st.markdown(
    """
    <h1 style="text-align:center; color:#333333; font-family:Arial;">
        📧 Email Spam Detection App
    </h1>
    <p style="text-align:center; font-size:18px; color:#555555;">
        Paste any email below and let the model classify it as <b>Spam</b> or <b>Ham</b>.
    </p>
    <hr style="border:1px solid #e0e0e0;">
    """,
    unsafe_allow_html=True
)

# -------------------------------
# LOAD MODEL + VECTORIZER
# -------------------------------
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("tfidf_vectorizer.pkl", "rb"))

# -------------------------------
# INPUT BOX
# -------------------------------
st.markdown("<br>", unsafe_allow_html=True)

email_text = st.text_area(
    "✉️ Enter Email Content:",
    height=200,
    placeholder="Type or paste the email content here..."
)

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------------
# PREDICT BUTTON
# -------------------------------
if st.button("🔍 Predict"):
    if email_text.strip() == "":
        st.warning("⚠️ Please enter some email text before predicting.")
    else:
        cleaned = clean_text(email_text)
        tfidf_input = vectorizer.transform([cleaned])
        prediction = model.predict(tfidf_input)[0]

        if prediction == 1:
            st.error(
                "🚨 **This is SPAM!**",
                icon="⚠️"
            )
        else:
            st.success(
                "✅ **This is a normal email.**",
                icon="✔️"
            )


# -------------------------------
# FOOTER
# -------------------------------
st.markdown(
    """
    <br><hr>
    <p style="text-align:center; color:#888888; font-size:14px;">
        Built with ❤️ using Streamlit and Machine Learning
    </p>
    """,
    unsafe_allow_html=True
)
