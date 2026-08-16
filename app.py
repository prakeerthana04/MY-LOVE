import streamlit as st
import streamlit.components.v1 as components

# ============================================================
# VISHNUETTAN LOVE QUEST ❤️
# മലയാളത്തിൽ എഴുതിയ ഒരു ചെറിയ പ്രണയ ഗെയിം
# ============================================================

st.set_page_config(
    page_title="Vishnuettan ❤️",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -------------------- SESSION STATE --------------------

if "level" not in st.session_state:
    st.session_state.level = 0

if "letters" not in st.session_state:
    st.session_state.letters = []

# -------------------- HELPER --------------------

def next_level(number):
    st.session_state.level = number
    st.rerun()

# -------------------- CSS --------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@400;500;600;700;800&family=Dancing+Script:wght@600;700&family=Orbitron:wght@500;700&display=swap');

.stApp {
    background:
        radial-gradient(circle at 10% 5%, rgba(255,40,120,.24), transparent 25%),
        radial-gradient(circle at 90% 10%, rgba(180,30,100,.22), transparent 25%),
        radial-gradient(circle at 50% 100%, rgba(255,0,90,.15), transparent 35%),
        linear-gradient(135deg, #12000d, #35001f 48%, #17000f);
    color: white;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    max-width: 1150px;
    padding-top: 20px;
    padding-bottom: 60px;
}

.title {
    text-align:center;
    font-family:'Dancing Script', cursive;
    font-size:clamp(48px, 8vw, 90px);
    color:#ff8fbd;
    text-shadow:0 0 15px #ff176e, 0 0 45px #ff176e;
    margin-top:15px;
}

.subtitle {
    text-align:center;
    font-family:'Baloo 2', cursive;
    font-size:24px;
    color:#ffd5e6;
    margin-top:-10px;
}

.hud {
    display:flex;
    justify-content:center;
    flex-wrap:wrap;
    gap:12px;
    margin:25px 0;
}

.badge {
    background:rgba(255,255,255,.08);
    border:1px solid rgba(255,120,180,.35);
    border-radius:40px;
    padding:9px 20px;
    color:#ffd2e4;
    font-family:'Baloo 2', cursive;
    font-size:17px;
}

.card {
    background:rgba(255,255,255,.07);
    border:1px solid rgba(255,130,190,.3);
    border-radius:30px;
    padding:38px;
    margin:25px 0;
    box-shadow:0 20px 60px rgba(0,0,0,.35);
    backdrop-filter:blur(16px);
}

.round-title {
    text-align:center;
    font-family:'Dancing Script', cursive;
    color:#ff9dc7;
    font-size:52px;
    text-shadow:0 0 18px rgba(255,50,140,.5);
}

.malayalam {
    font-family:'Baloo 2', sans-serif;
    text-align:center;
    font-size:21px;
    line-height:2;
    color:#ffe9f2;
}

.clue {
    background:rgba(255,30,120,.09);
    border:1px dashed rgba(255,160,205,.45);
    border-radius:25px;
    padding:25px;
    margin:25px 0;
    font-family:'Baloo 2', sans-serif;
    text-align:center;
    font-size:21px;
    line-height:2;
    color:#ffe1ed;
}

.letter {
    text-align:center;
    font-family:'Orbitron', sans-serif;
    font-size:80px;
    color:#ff75b6;
    text-shadow:0 0 20px #ff176e,0 0 55px #ff176e;
}

.heart-big {
    text-align:center;
    font-size:90px;
    animation:heartbeat 1.15s infinite;
    filter:drop-shadow(0 0 20px #ff185f);
}

@keyframes heartbeat {
    0%,100% { transform:scale(1); }
    50% { transform:scale(1.18); }
}

.love-note {
    text-align:center;
    font-family:'Dancing Script', cursive;
    color:#ffd0e4;
    font-size:31px;
    line-height:1.8;
}

.final-love {
    text-align:center;
    font-family:'Dancing Script', cursive;
    font-size:clamp(55px,9vw,110px);
    color:#ff79b5;
    text-shadow:0 0 15px #ff1d70,0 0 50px #ff1d70;
    animation:finalpulse 1.5s infinite;
}

@keyframes finalpulse {
    0%,100% {transform:scale(1);}
    50% {transform:scale(1.06);}
}

.stButton > button {
    width:100%;
    min-height:55px;
    border-radius:50px;
    border:1px solid #ff8fbd;
    background:linear-gradient(135deg,#e90058,#8e175f);
    color:white;
    font-family:'Baloo 2', sans-serif;
    font-size:19px;
    font-weight:700;
    box-shadow:0 7px 28px rgba(255,0,100,.28);
}

.stButton > button:hover {
    transform:translateY(-2px) scale(1.02);
    border-color:#ffd2e5;
    box-shadow:0 10px 38px rgba(255,0,100,.55);
}

.stTextInput input {
    text-align:center !important;
    border-radius:30px !important;
    background:rgba(255,255,255,.08) !important;
    color:white !important;
    font-family:'Baloo 2',sans-serif !important;
    font-size:19px !important;
}

[data-testid="stAlert"] {
    border-radius:20px;
    font-family:'Baloo 2',sans-serif;
}

.footer {
    text-align:center;
    font-family:'Dancing Script',cursive;
    color:#ffb5d3;
    font-size:30px;
    padding:45px 10px;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# FLOATING BACKGROUND HEARTS
# ============================================================

components.html("""
<style>
html,body{
    margin:0;
    padding:0;
    background:transparent;
    overflow:hidden;
}
.float-heart{
    position:fixed;
    bottom:-60px;
    pointer-events:none;
    z-index:9999;
    animation:up linear forwards;
}
@keyframes up{
    0%{transform:translateY(0) rotate(0);opacity:0}
    12%{opacity:.9}
    100%{transform:translateY(-115vh) rotate(360deg);opacity:0}
}
</style>
<script>
const hearts=["❤️","💕","💗","💖","💘","💞","🌹","✨"];
setInterval(()=>{
    const h=document.createElement("div");
    h.className="float-heart";
    h.textContent=hearts[Math.floor(Math.random()*hearts.length)];
    h.style.left=Math.random()*100+"vw";
    h.style.fontSize=(16+Math.random()*28)+"px";
    h.style.animationDuration=(5+Math.random()*7)+"s";
    document.body.appendChild(h);
    setTimeout(()=>h.remove(),14000);
},500);
</script>
""", height=1)

# ============================================================
# HEADER
# ============================================================

st.markdown("""
<div class="title">വிஷ്ണുവേട്ടാ... ❤️</div>
<div class="subtitle">നിനക്കായി ഒരാൾ ഒളിപ്പിച്ചുവെച്ച ഒരു ചെറിയ പ്രണയഗെയിം 💌</div>
""", unsafe_allow_html=True)

level = st.session_state.level

st.markdown(f"""
<div class="hud">
<div class="badge">🎮 Level {min(level + 1, 6)} / 6</div>
<div class="badge">💌 കണ്ടെത്തിയ അക്ഷരങ്ങൾ {len(st.session_state.letters)} / 5</div>
<div class="badge">❤️ Mission: എന്റെ ഹൃദയം കണ്ടെത്തുക</div>
</div>
""", unsafe_allow_html=True)

# ============================================================
# LEVEL 0 — INTRO
# ============================================================

if level == 0:

    st.markdown("""
<div class="card">
<div class="heart-big">❤️</div>
<div class="round-title">വെൽക്കം വിഷ്ണുവേട്ടാ... 🥹</div>

<div class="malayalam">
ഇത് ഒരു സാധാരണ ഗെയിം അല്ല...
<br><br>
എന്റെ മനസ്സിൽ ഒരുപാട് നാളായി ഒളിപ്പിച്ചുവെച്ച
<br>
കുറച്ച് സ്നേഹം നിനക്കായി ഇവിടെ വെച്ചിട്ടുണ്ട്. 💗
<br><br>
ഓരോ റൗണ്ടിലും ഒരു ചെറിയ clue.
<br>
ഓരോ clue-വിലും എന്റെ ഹൃദയത്തിന്റെ ഒരു ഭാഗം.
<br><br>
അവസാനം എല്ലാം ചേർത്താൽ...
<br>
<b>എനിക്ക് നിന്നോട് പറയാനുള്ള ഏറ്റവും വലിയ കാര്യം</b>
<br>
നീ തന്നെ കണ്ടെത്തും. ❤️
</div>
</div>
""", unsafe_allow_html=True)

    if st.button("💗 ഗെയിം തുടങ്ങാം, വിഷ്ണുവേട്ടാ"):
        next_level(1)

# ============================================================
# LEVEL 1 — HEART CHOICE
# ============================================================

elif level == 1:

    st.markdown("""
<div class="card">
<div class="round-title">റൗണ്ട് 1 — എന്റെ ഹൃദയം 💗</div>

<div class="malayalam">
മൂന്ന് ഹൃദയങ്ങൾ...
<br>
പക്ഷേ അതിൽ ഒന്ന് മാത്രമാണ് എന്റെ ഹൃദയത്തിലേക്കുള്ള വഴി. 👀
<br><br>
<b>Hint:</b> നിനക്ക് ഏറ്റവും special ആയി തോന്നുന്ന ഹൃദയം തിരഞ്ഞെടുക്കൂ...
<br>
കാരണം എന്റെ ഹൃദയം ഇതിനകം തന്നെ നിന്നെ തിരഞ്ഞെടുത്തിട്ടുണ്ട്. 🥹❤️
</div>
</div>
""", unsafe_allow_html=True)

    c1,c2,c3 = st.columns(3)

    with c1:
        if st.button("❤️ ഹൃദയം 1"):
            st.error("അയ്യോ... ഇത് എന്റെ ഹൃദയം അല്ല 😌 വീണ്ടും നോക്കൂ!")

    with c2:
        if st.button("💘 ഹൃദയം 2"):
            st.session_state.letters=["I"]
            next_level(2)

    with c3:
        if st.button("💜 ഹൃദയം 3"):
            st.warning("സുന്ദരമാണ്... പക്ഷേ എന്റെ ഹൃദയം അവിടെ അല്ല 😏")

# ============================================================
# LEVEL 2 — RIDDLE
# ============================================================

elif level == 2:

    st.markdown("""
<div class="card">
<div class="round-title">റൗണ്ട് 2 — എന്റെ ചെറിയ കടങ്കഥ 💌</div>

<div class="clue">
എന്നെ കാണാൻ കണ്ണുകൾ ആവശ്യമില്ല...
<br>
എന്നെ കേൾക്കാൻ ചെവികൾ ആവശ്യമില്ല...
<br>
പക്ഷേ എന്നെ അനുഭവിച്ചാൽ
<br>
ഒരു സാധാരണ ദിവസം പോലും special ആകും. ❤️
<br><br>
<b>ഞാൻ ആരാണ്?</b>
</div>
</div>
""", unsafe_allow_html=True)

    answer=st.text_input(
        "ഉത്തരം എഴുതൂ:",
        placeholder="ഒരു വാക്ക് മാത്രം... ❤️",
        key="riddle"
    )

    if st.button("💌 ഉത്തരം നോക്കാം"):

        if answer.strip().lower() in ["love","സ്നേഹം","പ്രണയം","സ്നേഹം ❤️"]:

            st.session_state.letters=["I","L"]
            next_level(3)

        else:
            st.error("ഹിന്റ്: അത് എന്റെ ഹൃദയത്തിൽ നിന്നാണ് വരുന്നത്... ❤️")

# ============================================================
# LEVEL 3 — MATCHING
# ============================================================

elif level == 3:

    st.markdown("""
<div class="card">
<div class="round-title">റൗണ്ട് 3 — ആരാണ് ആരുടെത്? 🫶</div>

<div class="malayalam">
ചില കാര്യങ്ങൾ ഒറ്റയ്ക്ക് പൂർണ്ണമാകില്ല...
<br><br>
ചന്ദ്രന് രാത്രി വേണം.
<br>
പൂവിന് സുഗന്ധം വേണം.
<br>
എന്റെ ഹൃദയത്തിന്... ? 👀❤️
<br><br>
ശരിയായ pair കണ്ടെത്തൂ.
</div>
</div>
""", unsafe_allow_html=True)

    choices=[
        ("🌹","🍕",False),
        ("🌙","☀️",False),
        ("❤️","❤️",True),
        ("🐱","🐶",False)
    ]

    cols=st.columns(4)

    for i,(a,b,correct) in enumerate(choices):

        with cols[i]:

            st.markdown(
                f'<div style="text-align:center;font-size:50px;padding:15px">{a} {b}</div>',
                unsafe_allow_html=True
            )

            if st.button(f"💗 Pair {i+1}",key=f"pair{i}"):

                if correct:
                    st.session_state.letters=["I","L","O"]
                    next_level(4)
                else:
                    st.warning("അത് അല്ല... എന്റെ ഹൃദയം എവിടെയാണെന്ന് വീണ്ടും ചിന്തിക്കൂ. 🥹")

# ============================================================
# LEVEL 4 — SECRET LOCK
# ============================================================

elif level == 4:

    st.markdown("""
<div class="card">
<div class="round-title">റൗണ്ട് 4 — എന്റെ ഹൃദയത്തിന്റെ Lock 🔐❤️</div>

<div class="malayalam">
ഈ lock തുറക്കാൻ മൂന്ന് നമ്പറുകൾ വേണം.
<br><br>
❤️ = 1
&nbsp;&nbsp;&nbsp;
💕 = 2
&nbsp;&nbsp;&nbsp;
💖 = 3
<br><br>
Code:
<br>
<b>❤️ + 💖 + 💕</b>
<br><br>
ശരിയായ code കണ്ടെത്തിയാൽ
<br>
എന്റെ ഹൃദയത്തിന്റെ മറ്റൊരു ഭാഗം നിനക്ക് കിട്ടും. 💌
</div>
</div>
""", unsafe_allow_html=True)

    lock=st.text_input(
        "3 digit code:",
        max_chars=3,
        placeholder="???",
        key="lock"
    )

    if st.button("🔐 ഹൃദയം തുറക്കൂ"):

        if lock.strip()=="132":
            st.session_state.letters=["I","L","O","V"]
            next_level(5)
        else:
            st.error("Lock തുറന്നില്ല 😈 Hint വീണ്ടും വായിക്കൂ!")

# ============================================================
# LEVEL 5 — FINAL QUESTION
# ============================================================

elif level == 5:

    st.markdown("""
<div class="card">
<div class="round-title">അവസാന റൗണ്ട്... 🌙</div>

<div class="malayalam">
ഇത്രയും ദൂരം നീ എത്തി...
<br><br>
ഇപ്പോൾ അവസാന ചോദ്യം മാത്രം. 🥹
<br><br>
ഒരാൾ നിന്റെ പേര് കേൾക്കുമ്പോൾ ചിരിക്കുന്നു...
<br>
നിന്റെ message വരുമ്പോൾ സന്തോഷിക്കുന്നു...
<br>
നിന്റെ ചെറിയ കാര്യങ്ങൾ പോലും ഓർത്തുവെക്കുന്നു...
<br>
നീ കൂടെയുണ്ടെങ്കിൽ ലോകം കുറച്ച് കൂടി മനോഹരമാകുന്നു...
<br><br>
<b>അങ്ങനെയൊരാളെ നീ എന്ത് ചെയ്യും?</b> ❤️
</div>
</div>
""", unsafe_allow_html=True)

    a,b=st.columns(2)

    with a:
        if st.button("😶 ഒന്നും പറയില്ല"):
            st.warning("അയ്യോ വിഷ്ണുവേട്ടാ 😂 അത്രയും clue തന്നിട്ടും ഒന്നും പറയില്ലേ? വീണ്ടും!")

    with b:
        if st.button("❤️ അവളോട് സ്നേഹം പറയാം"):
            st.session_state.letters=["I","L","O","V","E"]
            st.balloons()
            next_level(6)

# ============================================================
# FINAL — OPEN MY HEART
# ============================================================

else:

    st.markdown("""
<div class="card">
<div class="heart-big">❤️</div>

<div class="round-title">നീ എന്റെ ഹൃദയം കണ്ടെത്തി, വിഷ്ണുവേട്ടാ... 🥹</div>

<div class="malayalam">
I + L + O + V + E
<br><br>
ഇത്രയും ചെറിയ അക്ഷരങ്ങൾ...
<br>
പക്ഷേ ഇതിന്റെ അർത്ഥം എന്റെ ലോകം മുഴുവൻ ആണ്. ❤️
<br><br>

നിന്നോട് പറയാൻ ഒരുപാട് കാര്യങ്ങളുണ്ട്...
<br>
പക്ഷേ ചില സ്നേഹങ്ങൾ വാക്കുകളിൽ ഒതുങ്ങില്ല.
<br><br>

നിന്റെ ഒരു message എന്റെ mood മാറ്റും.
<br>
നിന്റെ ഒരു ചിരി എന്റെ ദിവസം മനോഹരമാക്കും.
<br>
നിന്റെ പേര് പോലും എന്റെ മുഖത്ത് ഒരു smile കൊണ്ടുവരും.
<br><br>

<b>എന്റെ favourite person...</b>
<br>
<b>എന്റെ favourite notification...</b>
<br>
<b>എന്റെ favourite smile...</b>
<br><br>

എല്ലാം കൂടി ചോദിച്ചാൽ...
<br>
ഉത്തരം ഒരാളാണ്.
<br><br>
<b>നീ. ❤️</b>
</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("""
<div class="final-love">
I LOVE YOU
<br>
വിഷ്ണുവേട്ടാ ❤️
</div>
""", unsafe_allow_html=True)

    # ========================================================
    # OPEN MY HEART — RED HEART BALLOON POP
    # ========================================================

    st.markdown("""
<div class="card">
<div class="round-title">💗 എന്റെ ഹൃദയം തുറക്കാമോ? 💗</div>

<div class="love-note">
ഈ button അമർത്തിയാൽ...
<br>
എന്റെ ഹൃദയത്തിൽ ഒളിപ്പിച്ചിരുന്ന
<br>
❤️ <b>വിഷ്ണുവേട്ടാ</b> ❤️
<br>
എല്ലായിടത്തും പറക്കും...
<br><br>
ഒന്ന് അമർത്തി നോക്കൂ. 🥹💋
</div>
</div>
""", unsafe_allow_html=True)

    components.html("""
<!DOCTYPE html>
<html>
<head>
<style>
body{
    margin:0;
    background:transparent;
    font-family:Arial,sans-serif;
    overflow:hidden;
}

#heartButton{
    display:block;
    margin:10px auto 20px;
    padding:17px 35px;
    border-radius:50px;
    border:2px solid #ff8bb8;
    background:linear-gradient(135deg,#ff004f,#b30045);
    color:white;
    font-size:20px;
    font-weight:bold;
    cursor:pointer;
    box-shadow:0 0 25px rgba(255,0,80,.5);
}

#heartButton:hover{
    transform:scale(1.05);
}

#stage{
    position:relative;
    width:100%;
    height:430px;
    overflow:hidden;
    border-radius:30px;
    background:
        radial-gradient(circle,#ff174d22 1px,transparent 1px);
    background-size:25px 25px;
}

.balloon{
    position:absolute;
    bottom:-140px;
    width:95px;
    height:115px;
    background:
        radial-gradient(circle at 30% 25%,#ffb0bd 0 8%,transparent 9%),
        linear-gradient(145deg,#ff001f,#b40025);
    border-radius:52% 48% 50% 50%;
    box-shadow:0 0 25px #ff174d;
    animation:fly 5.5s ease-out forwards;
    display:flex;
    align-items:center;
    justify-content:center;
    color:white;
    font-weight:bold;
    font-size:13px;
    text-align:center;
    text-shadow:0 1px 5px #500;
}

.balloon:before{
    content:"";
    position:absolute;
    bottom:-8px;
    left:43px;
    width:15px;
    height:15px;
    background:#a90024;
    transform:rotate(45deg);
}

.balloon:after{
    content:"";
    position:absolute;
    top:112px;
    left:47px;
    width:2px;
    height:160px;
    background:#ff8aa5;
}

@keyframes fly{
    0%{
        transform:translateY(0) rotate(-5deg) scale(.6);
        opacity:0;
    }
    10%{opacity:1;}
    50%{
        transform:translateY(-260px) rotate(7deg) scale(1);
    }
    100%{
        transform:translateY(-620px) rotate(-8deg) scale(1.05);
        opacity:0;
    }
}

.pop{
    position:absolute;
    font-size:38px;
    animation:pop 1s ease-out forwards;
    pointer-events:none;
}

@keyframes pop{
    0%{transform:scale(.3);opacity:0}
    30%{transform:scale(1.3);opacity:1}
    100%{transform:scale(1) translateY(-80px);opacity:0}
}

.message{
    position:absolute;
    left:50%;
    top:45%;
    transform:translate(-50%,-50%);
    color:#ffd9e6;
    font-family:Georgia,serif;
    font-size:32px;
    text-align:center;
    text-shadow:0 0 18px #ff164f;
    opacity:0;
    animation:showMessage 3s 1s forwards;
}

@keyframes showMessage{
    0%{opacity:0;transform:translate(-50%,-50%) scale(.6)}
    30%,80%{opacity:1;transform:translate(-50%,-50%) scale(1)}
    100%{opacity:0;transform:translate(-50%,-50%) scale(1.1)}
}
</style>
</head>

<body>

<button id="heartButton" onclick="releaseLove()">
    ❤️ OPEN MY HEART ❤️
</button>

<div id="stage"></div>

<script>
function releaseLove(){

    const stage=document.getElementById("stage");

    stage.innerHTML="";

    const msg=document.createElement("div");
    msg.className="message";
    msg.innerHTML="വിഷ്ണുവേട്ടാ... ❤️<br>എന്റെ ഹൃദയം നിനക്കാണ്.";
    stage.appendChild(msg);

    for(let i=0;i<38;i++){

        const b=document.createElement("div");

        b.className="balloon";
        b.innerHTML="❤️<br>VISHNUETTAN<br>❤️";

        b.style.left=(Math.random()*92)+"%";
        b.style.animationDelay=(Math.random()*2.5)+"s";
        b.style.animationDuration=(4.5+Math.random()*3)+"s";

        const size=.65+Math.random()*.65;
        b.style.transform="scale("+size+")";

        stage.appendChild(b);
    }

    for(let i=0;i<55;i++){

        setTimeout(()=>{

            const p=document.createElement("div");
            p.className="pop";
            p.innerHTML=["❤️","💖","💕","💘","✨","💗"][Math.floor(Math.random()*6)];

            p.style.left=(Math.random()*95)+"%";
            p.style.top=(35+Math.random()*55)+"%";

            stage.appendChild(p);

            setTimeout(()=>p.remove(),1000);

        },i*55);
    }

    document.getElementById("heartButton").innerHTML="💗 MY HEART IS YOURS, VISHNUETTAN 💗";
}
</script>

</body>
</html>
""", height=500)

    st.markdown("""
<div class="card">
<div class="love-note">
<b>വിഷ്ണുവേട്ടാ... ❤️</b>
<br><br>

നാളെ എന്തായിരിക്കും എന്ന് എനിക്ക് അറിയില്ല.
<br>
പക്ഷേ ഇന്ന് എന്റെ ഹൃദയത്തിൽ ഉള്ളത് എനിക്ക് അറിയാം.
<br><br>

നീ എന്റെ ജീവിതത്തിലെ
<br>
ഒരു chapter മാത്രമല്ല...
<br><br>

<b>എനിക്ക് വീണ്ടും വീണ്ടും വായിക്കാൻ തോന്നുന്ന
എന്റെ favourite story ആണ്. ❤️</b>
<br><br>

എത്ര ആളുകൾ വന്നാലും,
<br>
എത്ര ദിവസങ്ങൾ കഴിഞ്ഞാലും,
<br>
എന്റെ മനസ്സിൽ "special" എന്നൊരു ചെറിയ സ്ഥലം ഉണ്ടെങ്കിൽ...
<br><br>

<b>അവിടെ നീയുണ്ട്, വിഷ്ണുവേട്ടാ. 🥹❤️</b>
<br><br>

എന്റെ ചിരിയിലും...
<br>
എന്റെ ചെറിയ ദേഷ്യങ്ങളിലും...
<br>
എന്റെ random സംസാരങ്ങളിലും...
<br>
എന്റെ സ്വപ്നങ്ങളിലും...
<br><br>

<b>നീയുണ്ട്. ❤️</b>
<br><br>

അതുകൊണ്ട് തന്നെ,
<br>
ഇത് ഒരു game അല്ലായിരുന്നു.
<br>
ഇത് എന്റെ ഹൃദയം നിനക്ക് കാണിക്കാനുള്ള
<br>
ഒരു ചെറിയ excuse ആയിരുന്നു. 💌
<br><br>

<b>I LOVE YOU SO MUCH, VISHNUETTAN. ❤️</b>
</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("""
<div class="footer">
❤️ 💕 💖 💘 💞 💗 ❤️
<br><br>
എന്റെ ഹൃദയം നിറയെ സ്നേഹത്തോടെ...
<br>
<b>നിന്റെ സ്വന്തം ❤️</b>
</div>
""", unsafe_allow_html=True)

    if st.button("🔄 വീണ്ടും എന്റെ Love Quest കളിക്കൂ"):
        st.session_state.level=0
        st.session_state.letters=[]
        st.rerun()
