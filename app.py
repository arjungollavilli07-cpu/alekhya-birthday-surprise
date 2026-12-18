import streamlit as st

st.set_page_config(page_title="For Alekhya • Ammu 💗", page_icon="💗", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
html,body,[data-testid="stAppViewContainer"]{background:linear-gradient(145deg,#fff8fc,#ffe8f1 52%,#fff6fa);color:#642d47;font-family:'DM Sans',sans-serif}
[data-testid="stHeader"],[data-testid="stToolbar"],footer{visibility:hidden}
.block-container{max-width:850px;padding:1rem .8rem 2rem}
h1,h2{font-family:'Playfair Display',serif!important;color:#96375f!important}
h1{font-size:clamp(2.6rem,9vw,4.2rem)!important;line-height:1.08}
p{line-height:1.7}
[data-testid="stFileUploader"]{background:#fff9fc;border:1px solid #f4bfd2;border-radius:18px;padding:12px}
.stButton>button{border:0;border-radius:999px;background:linear-gradient(110deg,#ed6c9b,#bb4778);color:white;font-weight:700;padding:.65rem 1.1rem}
.card{background:#ffffffd9;border:1px solid #f6c4d6;border-radius:25px;box-shadow:0 12px 35px #ae486f15;padding:22px 16px;margin:16px 0;text-align:center}
.pill{display:inline-block;border-radius:999px;background:#ffe2ed;color:#a33d68;padding:9px 16px;font-weight:700}
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='card'><p style='letter-spacing:.18em;color:#c45b83;font-weight:700'>A LITTLE WORLD MADE JUST FOR YOU</p><h1>Happy Birthday,<br>Alekhya</h1><p>To my Ammu — you make ordinary days feel magical. This little corner of the internet is just for you. 💗</p><span class='pill'>21 December • Forever special</span></div>", unsafe_allow_html=True)

st.markdown("<div class='card'><h2>Our memory garden 📸</h2><p>Choose your favourite moments below. Your selected photos will appear right here.</p></div>", unsafe_allow_html=True)
photos = st.file_uploader("Choose up to 8 photos", type=["jpg","jpeg","png","webp"], accept_multiple_files=True, key="ammu_photos")
if photos:
    if len(photos) > 8:
        st.warning("Please select up to 8 photos.")
    else:
        st.success(f"{len(photos)} photo(s) selected successfully! 💗")
        cols = st.columns(2)
        for index, photo in enumerate(photos):
            with cols[index % 2]:
                st.image(photo, use_container_width=True)
                st.caption("One of my favourite moments ♡")
else:
    st.info("📷 Your memory garden is waiting for photos. Tap Browse files / Upload above.")

st.markdown("<div class='card'><h2>Your day, your magic 🎀</h2><p>Dear Ammu, I hope this year brings you soft mornings, loud laughter, beautiful adventures, and every little thing your heart wishes for.</p><p>🌷 Your kindness　✨ Your beautiful smile</p><p>🫶 The comfort you bring　🌙 Our little moments</p></div>", unsafe_allow_html=True)

st.markdown("<div class='card'><h2>A letter for my Ammu 💌</h2><p>Tap below to open your letter.</p></div>", unsafe_allow_html=True)
if st.button("Open my letter 💗"):
    st.session_state["letter_open"] = True
if st.session_state.get("letter_open", False):
    st.markdown("<div class='card' style='text-align:left;font-family:Georgia,serif;line-height:1.9'>My dearest Ammu,<br><br>If I could wrap a feeling into a gift, it would be the happiness you bring into my life. I hope you always see how precious you are, how much your smile matters, and how deeply you deserve to be loved.<br><br>May this new chapter be gentle with you and full of dreams coming true. Keep being your wonderful self. I’m grateful for you — today and every day.<br><br><b>Happy Birthday, Alekhya. You are my favourite kind of magic. ♡</b><br><br>With all my love,<br>Your person 💗</div>", unsafe_allow_html=True)

st.markdown("<div class='card'><h2>Make a wish, Ammu 🎂</h2><div style='font-size:4rem'>🎂</div><p>Close your eyes, make a wish, and tap below to blow out the candles.</p></div>", unsafe_allow_html=True)
if st.button("Blow out the candles ✨"):
    st.balloons()
    st.success("Wish sent into the universe! Happy Birthday, Ammu! 💗")

st.markdown("<div class='card'><h2>A song for you 🎵</h2><p>Choose an audio file to play your special song.</p></div>", unsafe_allow_html=True)
song = st.file_uploader("Choose a song (MP3, WAV or OGG)", type=["mp3","wav","ogg"], key="ammu_song")
if song:
    st.audio(song)

st.markdown("<div class='card'><h2>You are loved, Ammu. 💞</h2><p>Not just on your birthday. Not just on special days. In all the little in-between moments, too.</p><p>Made with love, just for Alekhya • 21 December 💗</p></div>", unsafe_allow_html=True)
