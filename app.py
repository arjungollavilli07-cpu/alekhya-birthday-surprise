import streamlit as st
import streamlit.components.v1 as components
import base64
from pathlib import Path

st.set_page_config(
    page_title="For Alekhya 💗",
    page_icon="💗",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
:root { --rose:#e85d8e; --deep:#9d315e; --ink:#5b2940; }
html, body, [data-testid="stAppViewContainer"] {
  background: radial-gradient(circle at 15% 8%, #fff7fb 0, transparent 34%),
              linear-gradient(155deg,#fff8fc 0%,#ffe8f1 48%,#fff5f8 100%);
  color:var(--ink); font-family:'DM Sans',sans-serif;
}
[data-testid="stHeader"], [data-testid="stToolbar"] { background:transparent; }
.block-container { max-width:760px; padding:1.2rem 1rem 3rem; }
h1,h2,h3 { font-family:'Playfair Display',serif !important; color:#8e3159 !important; }
.hero {
  text-align:center; padding:2.1rem 1rem 1.7rem; border:1px solid #f8c9da;
  border-radius:28px; background:rgba(255,255,255,.68);
  box-shadow:0 16px 45px rgba(174,72,111,.10);
}
.hero .eyebrow { letter-spacing:.18em; text-transform:uppercase; color:#c45b83; font-size:.72rem; font-weight:700; }
.hero h1 { font-size:clamp(2.5rem,9vw,4.4rem); line-height:1.05; margin:.5rem 0; }
.hero p { font-size:1rem; line-height:1.7; max-width:520px; margin:.7rem auto; }
.pill { display:inline-block; border-radius:999px; padding:.42rem .85rem; background:#ffe3ee; color:#a23b65; font-size:.82rem; font-weight:700; }
.panel {
  border:1px solid #f5c8d9; border-radius:22px; padding:1.1rem 1.15rem;
  background:rgba(255,255,255,.72); margin:.9rem 0;
  box-shadow:0 10px 28px rgba(174,72,111,.06);
}
.love-letter { font-family:'Playfair Display',serif; font-size:1.12rem; line-height:1.9; color:#74334f; }
.small { color:#a45b78; font-size:.88rem; }
div.stButton > button {
  border:0; border-radius:999px; color:white; font-weight:700;
  background:linear-gradient(110deg,#e85d8e,#bd4778); padding:.72rem 1.35rem;
  box-shadow:0 8px 18px rgba(195,65,116,.22); width:100%;
}
div.stButton > button:hover { color:white; border:0; transform:translateY(-1px); }
.stTextInput input, .stTextArea textarea { border-radius:14px !important; }
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# Floating hearts and confetti are decorative; the page remains usable without JavaScript.
components.html("""
<div id="hearts" aria-hidden="true"></div>
<style>
#hearts{position:fixed;inset:0;pointer-events:none;overflow:hidden;z-index:0}
.float-heart{position:absolute;bottom:-35px;opacity:0;animation:rise 10s linear infinite;color:#e98bad}
@keyframes rise{0%{transform:translateY(0) rotate(0);opacity:0}12%{opacity:.55}90%{opacity:.35}100%{transform:translateY(-110vh) rotate(35deg);opacity:0}}
</style>
<script>
const root=document.getElementById('hearts');
for(let i=0;i<17;i++){let h=document.createElement('span');h.className='float-heart';h.textContent=['♡','♥','✧'][i%3];h.style.left=(Math.random()*100)+'%';h.style.fontSize=(14+Math.random()*20)+'px';h.style.animationDelay=(Math.random()*10)+'s';h.style.animationDuration=(8+Math.random()*7)+'s';root.appendChild(h);}
</script>
""", height=0)

if "opened" not in st.session_state:
    st.session_state.opened = False
if "celebrate" not in st.session_state:
    st.session_state.celebrate = False

st.markdown("""
<div class="hero">
  <div class="eyebrow">a little world made just for you</div>
  <div style="font-size:2rem;margin:.55rem 0">♡ ✨ ♡</div>
  <h1>Happy Birthday,<br>Alekhya</h1>
  <p>To my Ammu — you make ordinary days feel magical. This little corner of the internet is just for you. 💗</p>
  <span class="pill">21 December • Forever special</span>
</div>
""", unsafe_allow_html=True)

st.write("")
if not st.session_state.opened:
    st.markdown("<div style='text-align:center;color:#9e5574'>There's a surprise waiting behind this little button…</div>", unsafe_allow_html=True)
    if st.button("Open your surprise  💌"):
        st.session_state.opened = True
        st.rerun()
else:
    st.balloons()
    st.markdown("<div class='panel' style='text-align:center'><div style='font-size:2.5rem'>🎀 💗 🎂 💗 🎀</div><h2>Your day, your magic</h2><p>Dear Ammu, I hope this year brings you soft mornings, loud laughter, beautiful adventures, and every little thing your heart wishes for.</p></div>", unsafe_allow_html=True)

st.markdown("<h2 style='text-align:center'>A few reasons you're special</h2>", unsafe_allow_html=True)
cols = st.columns(2)
reasons = [("🌷","Your kindness"),("✨","Your beautiful smile"),("🫶","The comfort you bring"),("🌙","The way you make moments memorable")]
for col,(emoji,label) in zip(cols*2,reasons):
    with col:
        st.markdown(f"<div class='panel' style='text-align:center;padding:1.15rem .5rem'><div style='font-size:1.8rem'>{emoji}</div><b>{label}</b></div>", unsafe_allow_html=True)

st.markdown("<h2 style='text-align:center'>Our little memory garden 📸</h2>", unsafe_allow_html=True)
st.markdown("<p class='small' style='text-align:center'>Add your favourite pictures here before sharing the page. They stay in this session unless you add them to the project yourself.</p>", unsafe_allow_html=True)
uploads = st.file_uploader("Choose photos for the memory garden", type=["png","jpg","jpeg","webp"], accept_multiple_files=True)
if uploads:
    for start in range(0,len(uploads),2):
        cols = st.columns(2)
        for col, photo in zip(cols, uploads[start:start+2]):
            with col:
                st.image(photo, use_container_width=True)
                st.caption(photo.name)
else:
    st.markdown("<div class='panel' style='text-align:center;color:#b06a87'>📷 Your favourite moments go here.<br><span class='small'>Upload a few photos above to make this page yours.</span></div>", unsafe_allow_html=True)

st.markdown("<h2 style='text-align:center'>A letter for my Ammu 💌</h2>", unsafe_allow_html=True)
st.markdown("""
<div class="panel love-letter">
My dearest Ammu,<br><br>
If I could wrap a feeling into a gift, it would be the happiness you bring into my life. I hope you always see how precious you are, how much your smile matters, and how deeply you deserve to be loved.<br><br>
May this new chapter be gentle with you and full of dreams coming true. Keep being your wonderful self. No fancy words can say it perfectly, but I’m grateful for you — today and every day.<br><br>
<strong>Happy Birthday, Alekhya. You are my favourite kind of magic. ♡</strong><br><br>
<span style="font-family:'DM Sans',sans-serif;font-size:.9rem">With all my love,<br>Your person 💗</span>
</div>
""", unsafe_allow_html=True)

st.markdown("<h2 style='text-align:center'>Make a wish, Ammu 🎂</h2>", unsafe_allow_html=True)
st.markdown("<div class='panel' style='text-align:center'><div style='font-size:4rem'>🎂</div><p>Close your eyes, make a wish, and let the universe hear it.</p></div>", unsafe_allow_html=True)
if st.button("Send birthday magic ✨"):
    st.session_state.celebrate = True
    st.snow()
    st.success("A thousand wishes, hugs and happy moments are coming your way, Ammu! 💗")

st.markdown("<h2 style='text-align:center'>One last thing…</h2>", unsafe_allow_html=True)
st.markdown("""
<div class="hero" style="padding:1.6rem 1rem">
  <div style="font-size:2.3rem">💞</div>
  <h2 style="margin:.3rem">You are loved, Ammu.</h2>
  <p>Not just on your birthday. Not just on special days. In all the little in-between moments, too.</p>
  <div style="font-size:1.5rem">♡ ♡ ♡</div>
</div>
""", unsafe_allow_html=True)

st.write("")
st.caption("Made with love, just for Alekhya • Replace the sample message and add your photos before sharing.")
