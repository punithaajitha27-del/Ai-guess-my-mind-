import random
import streamlit as st

st.set_page_config(page_title="Cyber Shield", page_icon="🛡️", layout="centered")

QUESTIONS = [
    ("Someone asks you for an OTP. What should you do?",
     ["Share it if they sound friendly", "Never share it", "Post it in a group", "Send it after asking their name"],
     "Never share it", "An OTP is private. Never tell it to someone who contacts you."),
    ("A message says you won a prize and asks you to click a link. What is safest?",
     ["Click quickly", "Forward it", "Do not click; verify through the official website", "Enter your details"],
     "Do not click; verify through the official website", "Unexpected prize messages can be scams. Verify offers independently."),
    ("Which password practice is safest?",
     ["Use 123456", "Use your name", "Use a long, unique password", "Reuse one password everywhere"],
     "Use a long, unique password", "Use a different, hard-to-guess password for each important account."),
    ("What does two-factor authentication (2FA) add?",
     ["An extra verification step", "A public profile photo", "Faster internet", "Unlimited storage"],
     "An extra verification step", "2FA adds another layer of protection beyond your password."),
    ("A stranger asks for your home address and school name. What should you do?",
     ["Share both", "Share only your school", "Keep them private and tell a trusted adult if concerned", "Post them publicly"],
     "Keep them private and tell a trusted adult if concerned", "Keep identifying details private, especially with people you do not know."),
    ("You find a USB drive you do not recognize. What is safest?",
     ["Plug it in", "Give it to trusted IT staff", "Try it on a friend's computer", "Open every file"],
     "Give it to trusted IT staff", "Unknown USB drives may contain unsafe files. Let IT staff handle them."),
    ("What should you do before installing a new app?",
     ["Check the official store, developer and permissions", "Install any link sent by a stranger", "Ignore permissions", "Download from an unknown site"],
     "Check the official store, developer and permissions", "Use trusted app stores and review requested permissions."),
    ("Someone bullies you online. What is a good response?",
     ["Insult them back", "Share their private information", "Save evidence, block/report, and tell a trusted adult", "Threaten them from a fake account"],
     "Save evidence, block/report, and tell a trusted adult", "Do not retaliate. Keep evidence and ask a trusted adult for help."),
    ("You are using public Wi-Fi. Which action is safest?",
     ["Do banking without checking", "Avoid sensitive transactions on untrusted Wi-Fi", "Turn off your device password", "Share files with everyone"],
     "Avoid sensitive transactions on untrusted Wi-Fi", "Be cautious on public networks, especially with sensitive information."),
    ("A website address looks almost like your bank's real address. What should you do?",
     ["Enter your password", "Check carefully and use the official app or saved address", "Trust its logo", "Forward the link"],
     "Check carefully and use the official app or saved address", "Scam sites can copy logos and use look-alike addresses."),
    ("An attachment arrives from an unknown sender. What should you do?",
     ["Open it immediately", "Download it everywhere", "Do not open it; verify the sender", "Disable security software"],
     "Do not open it; verify the sender", "Unexpected attachments can be unsafe. Verify the sender separately."),
    ("Why review app permissions?",
     ["Let every app access everything", "Ensure apps only access what they need", "Improve Wi-Fi speed", "Remove your screen lock"],
     "Ensure apps only access what they need", "Limit permissions to what is necessary."),
    ("What is phishing?",
     ["A trick to get information or make you click unsafe links", "A screen cleaner", "A keyboard", "A Wi-Fi booster"],
     "A trick to get information or make you click unsafe links", "Phishing messages pretend to be trustworthy to trick people."),
    ("You receive a login alert you did not cause. What should you do?",
     ["Ignore it", "Use the official app/site to secure your account", "Reply with your password", "Click any link without checking"],
     "Use the official app/site to secure your account", "Go directly to the official service, review activity, and change your password."),
    ("Which information is safest to share publicly?",
     ["Home address", "Passwords", "A general hobby that does not identify you", "Live location"],
     "A general hobby that does not identify you", "Avoid posting passwords, addresses, live location, or identifying details."),
]

if "screen" not in st.session_state:
    st.session_state.screen = "home"
if "round" not in st.session_state:
    st.session_state.round = 0

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');
.stApp {
 background:linear-gradient(-45deg,#fff7f7,#ffe0e3,#fff0f0,#ffd0d6);
 background-size:400% 400%; animation:bgmove 14s ease infinite;
}
@keyframes bgmove {0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
.block-container{max-width:850px;padding-top:1.4rem;padding-bottom:3rem}
html,body,[class*="css"]{font-family:'Poppins',sans-serif}
.stApp,.stApp p,.stApp label,.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stMarkdownContainer"] p,.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] p,.stApp [data-testid="stCaptionContainer"]{
 color:#342020!important
}
.stApp h1,.stApp h2,.stApp h3{color:#a50018!important}
[data-testid="stTextInput"] input{color:#302020!important;background:white!important;border:2px solid #d94b5b!important;border-radius:12px}
[data-testid="stTextInput"] input::placeholder{color:#806d6d!important;opacity:1}
[data-testid="stRadio"]{background:#fff;border:1px solid #ef9aa4;border-radius:15px;padding:12px 16px}
[data-testid="stRadio"] label{color:#342020!important}
.stButton>button,.stFormSubmitButton>button{
 width:100%;min-height:50px;border:0;border-radius:14px;
 background:linear-gradient(90deg,#a90020,#ed2939);color:white!important;
 font-weight:800;font-size:16px;box-shadow:0 5px 15px #b000202e
}
.stButton>button:hover,.stFormSubmitButton>button:hover{transform:translateY(-2px)}
[data-testid="stMetric"]{background:white;border:1px solid #ef9aa4;border-radius:15px;padding:12px}
[data-testid="stMetric"] label,[data-testid="stMetricValue"]{color:#8b0018!important}
.hero,.panel{background:#ffffffed;border:2px solid #e34b5b;border-radius:22px;padding:20px 14px;text-align:center;box-shadow:0 8px 24px #a0001917;margin-bottom:18px}
.title{color:#a50018;font-size:clamp(32px,7vw,48px);font-weight:800;line-height:1.15}
.sub{color:#c51d32;font-weight:700}
.doll{display:inline-block;font-size:44px;animation:dance 1.2s infinite ease-in-out}
.walk{display:inline-block;font-size:44px;animation:walk 1.8s infinite ease-in-out}
.robot{display:inline-block;font-size:48px;animation:floaty 2s infinite ease-in-out}
.shield{display:inline-block;font-size:54px;animation:pulse 1.7s infinite}
@keyframes dance{0%,100%{transform:rotate(-10deg) translateY(0)}50%{transform:rotate(10deg) translateY(-10px)}}
@keyframes walk{0%,100%{transform:translateX(-12px) rotate(-7deg)}50%{transform:translateX(12px) rotate(7deg)}}
@keyframes floaty{0%,100%{transform:translateY(0)}50%{transform:translateY(-13px)}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.13)}}
hr{border-color:#e9a0a8}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
 <div><span class="doll">💃</span><span class="shield">🛡️</span>
 <span class="robot">🤖</span><span class="walk">🕵️</span><span class="doll">💃</span></div>
 <div class="title">CYBER SHIELD</div>
 <div class="sub">🚨 CYBER SAFETY CHALLENGE 🚨</div>
 <p style="color:#a50018;font-weight:700">🔴 THINK BEFORE YOU CLICK · STAY SAFE 🔐</p>
</div>
""", unsafe_allow_html=True)

def start_game(name):
    st.session_state.questions = random.sample(QUESTIONS, 10)
    st.session_state.player = name.strip()
    st.session_state.round += 1
    st.session_state.screen = "quiz"

if st.session_state.screen == "home":
    st.markdown("""
    <div class="panel">
      <div style="font-size:48px">👩‍💻 🔐 🦸</div>
      <h2 style="color:#a50018">BECOME A CYBER HERO!</h2>
      <p>Answer 10 questions and test your cyber safety knowledge.</p>
      <b style="color:#a50018">10 QUESTIONS · INSTANT SCORE · SAFETY TIPS</b>
    </div>
    """, unsafe_allow_html=True)
    name = st.text_input("👤 Enter your name", placeholder="Type your name...")
    st.markdown("### 🎯 Your mission")
    st.write("Choose the safest action in each online situation.")
    if st.button("🚀 START CHALLENGE"):
        if not name.strip():
            st.warning("Please enter your name first.")
        else:
            start_game(name)
            st.rerun()

elif st.session_state.screen == "quiz":
    st.markdown(f'<div class="panel"><b>PLAYER: {st.session_state.player}</b><h2>🔴 CYBER MISSION</h2><p>Round {st.session_state.round} · 10 questions</p></div>', unsafe_allow_html=True)
    with st.form(key=f"quiz_{st.session_state.round}"):
        answers = []
        for i, q in enumerate(st.session_state.questions):
            st.markdown(f"### Question {i+1} / 10")
            st.markdown(f"**{q[0]}**")
            answers.append(st.radio("Choose one answer:", q[1], key=f"answer_{st.session_state.round}_{i}"))
            st.divider()
        submitted = st.form_submit_button("🔐 SUBMIT MY ANSWERS")
    if submitted:
        st.session_state.answers = answers
        st.session_state.score = sum(a == q[2] for a, q in zip(answers, st.session_state.questions))
        st.session_state.screen = "result"
        st.rerun()

elif st.session_state.screen == "result":
    score = st.session_state.score
    st.balloons()
    st.markdown('<div class="hero"><div><span class="doll">💃</span><span class="shield">🏆</span><span class="robot">🤖</span></div><div class="title">MISSION COMPLETE!</div><div class="sub">YOUR CYBER SAFETY REPORT</div></div>', unsafe_allow_html=True)
    st.markdown(f"### 👏 Well done, {st.session_state.player}!")
    st.metric("Your score", f"{score} / 10")
    st.progress(score / 10)
    if score == 10:
        st.success("🏆 CYBER HERO! Perfect score!")
        level = "Cyber Safety Expert"
    elif score >= 7:
        st.success("🛡️ GREAT JOB! You have good cyber safety awareness.")
        level = "Cyber Smart"
    elif score >= 4:
        st.warning("💡 GOOD START! Review the tips and keep practicing.")
        level = "Safety Learner"
    else:
        st.info("🌱 KEEP LEARNING! Practice helps you stay safer online.")
        level = "Beginner"
    st.markdown(f'<div class="panel"><div style="font-size:48px">🛡️</div><h2>{level}</h2><p>Think carefully before sharing, clicking, or downloading.</p></div>', unsafe_allow_html=True)
    st.markdown("### 📝 Answer review")
    for i, q in enumerate(st.session_state.questions):
        with st.expander(f"Question {i+1}: {q[0]}"):
            user = st.session_state.answers[i]
            st.write(f"**Your answer:** {user}")
            st.write(f"**Correct answer:** {q[2]}")
            if user == q[2]:
                st.success("Correct!")
            else:
                st.error("Not quite. Learn from the explanation.")
            st.info(q[3])
    st.markdown("### 🔐 Remember")
    st.write("- Never share passwords or OTPs.\n- Check links and website addresses.\n- Use unique passwords and enable 2FA.\n- Keep personal information private.\n- Report suspicious messages or online bullying to a trusted adult.")
    if st.button("🔄 PLAY AGAIN - NEW QUESTIONS"):
        st.session_state.screen = "home"
        st.rerun()

st.markdown("""
<hr><div style="text-align:center;color:#6f343b;padding:10px">
<div style="font-size:28px">🔴 🛡️ 🔐</div><b>CYBER SHIELD</b><br>
<small>STAY ALERT · STAY PRIVATE · STAY SAFE</small><br>
<small>Educational cyber safety quiz project</small></div>
""", unsafe_allow_html=True)
