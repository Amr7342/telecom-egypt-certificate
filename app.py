import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="Certificate of Completion",
    page_icon=":trophy:",
    layout="wide"
)

st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stImage > img {
        display: block;
        margin-left: auto;
        margin-right: auto;
    }
    </style>
""", unsafe_allow_html=True)

try:
    logo = Image.open("assets/company_logo.png")
    background = Image.open("assets/certificate_bg.png")
except:
    st.error("⚠️ لم يتم العثور على الصور في فولدر assets")

col1, col2, col3 = st.columns([1, 4, 1])
with col1:
    st.image(logo, width=50) 

with col2:
    st.markdown(
        "<h1 style='color:#003A8F; font-size:45px; text-align:center; margin-top:10px;'>Certificate of Completion</h1>",
        unsafe_allow_html=True
    )

_, cert_col, _ = st.columns([1, 5, 1])
with cert_col:
    st.image(background, use_container_width=True)

recipient_name = "Amr AboArab"
certificate_title = "Advanced Statistics & Probability"
issued_by = "Telecom Egypt"
issue_date = "09 / 02 / 2026"

st.markdown(f"""
    <div style='text-align:center; font-size:20px; margin-top:30px; font-family: sans-serif;'>
        <p>This is to certify that</p>
        <h2 style='color:#003A8F; font-size:35px; margin-bottom:10px;'>{recipient_name}</h2>
        <p>has successfully completed the</p>
        <h3 style='font-size:26px; color:#333;'>"{certificate_title}" course</h3>
        <p style='margin-top:20px;'><b>Issued by:</b> {issued_by}</p>
        <p style='font-size:16px; color:gray;'>
            <b>Date:</b> {issue_date}
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br><hr>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; font-size:14px; color:gray;'>This certificate is a digital representation of a corporate-issued credential.</p>",
    unsafe_allow_html=True
)

