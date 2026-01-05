import streamlit as st
import random
import time


st.set_page_config(
    page_title="Number Generator",
    page_icon="🎲",
    layout="centered"
)


st.markdown("""
<style>
body {
    background-color: #0f172a;
}

.main {
    background-color: #0f172a;
}

.card {
    background: linear-gradient(135deg, #1e293b, #020617);
    border-radius: 20px;
    padding: 30px;
    box-shadow: 0px 10px 30px rgba(0,0,0,0.4);
}

.title {
    font-size: 3rem;
    font-weight: 800;
    text-align: center;
    color: #f8fafc;
}

.subtitle {
    text-align: center;
    color: #94a3b8;
    font-size: 1.1rem;
    margin-bottom: 30px;
}

.result {
    font-size: 4rem;
    font-weight: 900;
    color: #38bdf8;
    text-align: center;
    margin-top: 20px;
}

.footer {
    text-align: center;
    color: #64748b;
    margin-top: 40px;
    font-size: 0.9rem;
}
</style>
""", unsafe_allow_html=True)


st.markdown('<div class="card">', unsafe_allow_html=True)

st.markdown('<div class="title">🎲 Number Generator</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Choose your range and generate a random number</div>',
    unsafe_allow_html=True
)

# Range selection
col1, col2 = st.columns(2)
with col1:
    min_num = st.slider("Minimum", 0, 500, 1)
with col2:
    max_num = st.slider("Maximum", 1, 1000, 100)

st.markdown("<br>", unsafe_allow_html=True)


generate = st.button("✨ Generate Number", use_container_width=True)


if generate:
    with st.spinner("Generating..."):
        time.sleep(0.5)

    number = random.randint(min_num, max_num)
    st.markdown(f'<div class="result">{number}</div>', unsafe_allow_html=True)
    st.balloons()

st.markdown('</div>', unsafe_allow_html=True)


st.markdown(
    '<div class="footer">Built with Streamlit 🚀</div>',
    unsafe_allow_html=True
)
