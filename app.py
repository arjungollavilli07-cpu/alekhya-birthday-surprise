import streamlit as st
import cloudinary
import cloudinary.uploader
import cloudinary.api
import streamlit.components.v1 as components
import base64

cloudinary.config(
    cloud_name=st.secrets["CLOUDINARY_CLOUD_NAME"],
    api_key=st.secrets["CLOUDINARY_API_KEY"],
    api_secret=st.secrets["CLOUDINARY_API_SECRET"],
    secure=True
)

st.set_page_config(page_title="For Alekhya • Ammu 💗", page_icon="💗", layout="centered")
st.markdown('''
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
html,body,[data-testid="stAppViewContainer"]{background:linear-gradient(145deg,#fff8fc,#ffe8f1 52%,#fff6fa);color:#642d47;font-family:'DM Sans',sans-serif}
[data-testid="stHeader"],[data-testid="stToolbar"],footer{visibility:hidden}
.block-container{max-width:900px;padding:1rem .8rem 2rem}
div[data-testid="stFileUploader"]{background:#ffffffb8;border:1px solid #f4bfd2;border-radius:18px;padding:12px}
</style>
''', unsafe_allow_html=True)

st.markdown("<h2 style='text-align:center'>A little more magic for Ammu 💗</h2><p style='text-align:center'>Add photos or a song below, then enjoy the surprise.</p>", unsafe_allow_html=True)
with st.expander("📸 Add favourite photos", expanded=False):
    photos = st.file_uploader("Choose up to 8 photos", type=["jpg","jpeg","png","webp"], accept_multiple_files=True)
with st.expander("🎵 Add a song (optional)", expanded=False):
    audio = st.file_uploader("Choose an audio file", type=["mp3","wav","ogg"])

photo_html = ""
if photos:
    for f in photos[:8]:
        b64 = base64.b64encode(f.getvalue()).decode()
        photo_html += f'<figure class="polaroid"><img src="data:{f.type or "image/jpeg"};base64,{b64}"><figcaption>One of my favourite moments ♡</figcaption></figure>'
else:
    photo_html = '<div class="empty">📷 Upload photos above to fill this little memory garden.</div>'

audio_html = ""
if audio:
    b64 = base64.b64encode(audio.getvalue()).decode()
    audio_html = f'<audio controls src="data:{audio.type or "audio/mpeg"};base64,{b64}"></audio>'
else:
    audio_html = '<p class="note">Add your chosen song using the audio uploader above.</p>'

page = r'''<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
*{box-sizing:border-box}body{margin:0;background:transparent;color:#66304a;font-family:'DM Sans',sans-serif}.wrap{max-width:800px;margin:auto;padding:8px 8px 35px}
.hero,.card{background:#ffffffc9;border:1px solid #f6c4d6;border-radius:27px;box-shadow:0 15px 42px #ae486f17;padding:27px 17px;margin:14px 0;text-align:center}
.kicker{font-size:.72rem;letter-spacing:.2em;text-transform:uppercase;color:#c45b83;font-weight:700}h1,h2{font-family:'Playfair Display',serif;color:#96375f;margin:.55rem 0}h1{font-size:clamp(2.6rem,10vw,4.4rem);line-height:1.05}h2{font-size:clamp(2rem,7vw,2.8rem)}p{line-height:1.75}.pill{display:inline-block;border-radius:999px;background:#ffe2ed;color:#a33d68;padding:10px 17px;font-weight:700}
.btn{border:0;border-radius:999px;padding:13px 20px;background:linear-gradient(110deg,#ed6c9b,#bb4778);color:white;font-weight:700;font-size:1rem;cursor:pointer;margin:6px}.alt{background:#ffe4ee;color:#9d3e67}.hidden{display:none!important}.spark{font-size:2rem;margin:12px}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.reason{background:#fff2f7;border:1px solid #f7d1df;border-radius:17px;padding:17px 6px;font-weight:600}.reason span{display:block;font-size:1.8rem;margin-bottom:6px}
.envelope{position:relative;width:min(245px,75vw);height:155px;margin:25px auto 15px;background:#f4a9c4;border-radius:8px;cursor:pointer;box-shadow:0 12px 24px #a84c7430}.envelope:before{content:"";position:absolute;inset:0;background:#ffdce8;clip-path:polygon(0 0,100% 0,50% 60%);transform-origin:top;transition:transform .7s;z-index:3}.envelope.open:before{transform:rotateX(180deg)}.envelope:after{content:"";position:absolute;bottom:0;left:0;width:0;height:0;border-left:122px solid #f8c3d5;border-right:122px solid #ef9fbd;border-top:90px solid transparent;z-index:2}.seal{position:absolute;z-index:4;left:calc(50% - 19px);top:60px;background:#c94f80;color:white;border-radius:50%;width:38px;height:38px;display:grid;place-items:center}
.letter{background:#fff9fc;border:1px solid #f3c5d7;border-radius:20px;padding:20px;text-align:left;font-family:'Playfair Display',serif;font-size:1.08rem;line-height:1.9;color:#74334f}.cake{font-size:5rem}.polaroids{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:18px}.polaroid{background:white;padding:9px 9px 13px;box-shadow:0 7px 18px #9e54701c;margin:0;transform:rotate(-1deg)}.polaroid:nth-child(even){transform:rotate(1.5deg)}.polaroid img{width:100%;height:175px;object-fit:cover}.polaroid figcaption{font-family:'Playfair Display',serif;font-size:.85rem;padding-top:8px}.empty{border:1px dashed #e9a9c2;border-radius:18px;padding:25px;background:#fff6fa}.note{color:#a35d7a}.final{background:linear-gradient(135deg,#fff,#ffe4ef);border:1px solid #f5bfd2;border-radius:25px;padding:25px 12px;text-align:center}
#confetti{position:fixed;inset:0;pointer-events:none;overflow:hidden;z-index:20}.piece{position:absolute;top:-20px;font-size:22px;animation:fall 3.4s linear forwards}@keyframes fall{to{transform:translateY(110vh) rotate(650deg);opacity:0}}
@media(max-width:420px){.hero,.card{padding:23px 13px}.polaroid img{height:140px}}
</style></head><body><div id="confetti"></div><main class="wrap">
<section class="hero"><div class="kicker">a little world made just for you</div><div class="spark">♡ ✨ ♡</div><h1>Happy Birthday,<br>Alekhya</h1><p>To my Ammu — you make ordinary days feel magical. This little corner of the internet is just for you. 💗</p><div class="pill">21 December • Forever special</div><br><button class="btn" onclick="welcome()">Open your surprise 💌</button><p id="welcomeText" class="hidden">You are today's most beautiful reason to celebrate. 🌷</p></section>
<section class="card"><div class="spark">🎀 💗 🎂 💗 🎀</div><h2>Your day, your magic</h2><p>Dear Ammu, I hope this year brings you soft mornings, loud laughter, beautiful adventures, and every little thing your heart wishes for.</p><div class="grid"><div class="reason"><span>🌷</span>Your kindness</div><div class="reason"><span>✨</span>Your beautiful smile</div><div class="reason"><span>🫶</span>The comfort you bring</div><div class="reason"><span>🌙</span>Our little moments</div></div></section>
<section class="card"><h2>Our memory garden 📸</h2><p>Little moments, forever treasures.</p><div class="polaroids">__PHOTOS__</div></section>
<section class="card"><h2>A letter for my Ammu 💌</h2><p>Tap the envelope to open your letter.</p><div id="env" class="envelope" onclick="openLetter()"><div class="seal">♡</div></div><button class="btn alt" onclick="openLetter()">Open my letter</button><div id="letter" class="letter hidden">My dearest Ammu,<br><br>If I could wrap a feeling into a gift, it would be the happiness you bring into my life. I hope you always see how precious you are, how much your smile matters, and how deeply you deserve to be loved.<br><br>May this new chapter be gentle with you and full of dreams coming true. Keep being your wonderful self. I’m grateful for you — today and every day.<br><br><b>Happy Birthday, Alekhya. You are my favourite kind of magic. ♡</b><br><br>With all my love,<br>Your person 💗</div></section>
<section class="card"><h2>Make a wish, Ammu 🎂</h2><div id="flames" style="font-size:2rem">🕯️ 🕯️ 🕯️</div><div id="cake" class="cake">🎂</div><p id="cakeText">Close your eyes, make a wish, and tap below to blow out the candles.</p><button class="btn" onclick="blow()">Blow out the candles ✨</button><button class="btn alt" onclick="party()">Celebrate again 🎉</button></section>
<section class="card"><h2>A song for you 🎵</h2>__AUDIO__</section>
<section class="final"><div class="spark">💞</div><h2>You are loved, Ammu.</h2><p>Not just on your birthday. Not just on special days. In all the little in-between moments, too.</p>♡ ♡ ♡</section><p style="text-align:center;color:#b16c89">Made with love, just for Alekhya • 21 December 💗</p></main>
<script>
function confetti(){let root=document.getElementById('confetti'),symbols=['💗','🌸','✨','💕','🎀'];for(let i=0;i<38;i++){let s=document.createElement('span');s.className='piece';s.textContent=symbols[Math.floor(Math.random()*symbols.length)];s.style.left=Math.random()*100+'%';s.style.animationDelay=Math.random()+'s';root.appendChild(s);setTimeout(()=>s.remove(),4500)}}
function welcome(){document.getElementById('welcomeText').classList.remove('hidden');confetti()}
function openLetter(){document.getElementById('env').classList.add('open');document.getElementById('letter').classList.remove('hidden');confetti()}
function blow(){document.getElementById('flames').classList.add('hidden');document.getElementById('cakeText').textContent='Wish sent into the universe! Happy Birthday, Ammu! 💗';confetti()}
function party(){document.getElementById('flames').classList.remove('hidden');document.getElementById('cakeText').textContent='Make a wish, Ammu!';confetti()}
</script></body></html>'''
page = page.replace("__PHOTOS__", photo_html).replace("__AUDIO__", audio_html or '<p class="note">Add your song using the audio uploader above.</p>')
components.html(page, height=3400, scrolling=True)
