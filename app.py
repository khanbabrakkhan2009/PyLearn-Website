import streamlit as st
st.set_page_config(page_title="PyLearn | Python Learning", page_icon="🐍", layout="wide")
st.markdown('''
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
.stApp{background:radial-gradient(ellipse at 75% 0%,rgba(91,33,182,.2),transparent 35%),#080b14}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
h1,h2,h3{font-family:'Space Grotesk',sans-serif!important;letter-spacing:-.03em}
.block-container{padding-top:2rem;max-width:1300px}
[data-testid="stSidebar"]{background:#0d1220;border-right:1px solid #20283b}
[data-testid="stMetric"]{background:linear-gradient(145deg,#141b2c,#0e1422);border:1px solid #273149;padding:16px;border-radius:16px}
.hero{padding:38px;border:1px solid #30304f;border-radius:24px;background:linear-gradient(120deg,rgba(91,33,182,.28),rgba(8,145,178,.12)),#101525;animation:rise .7s ease-out}
.hero h1{font-size:clamp(2.5rem,5vw,4.5rem);line-height:1.05;margin:0}
.gradient{background:linear-gradient(90deg,#c4b5fd,#67e8f9);-webkit-background-clip:text;color:transparent}
.eyebrow{color:#a5b4fc;text-transform:uppercase;letter-spacing:.18em;font-size:.75rem;font-weight:800}
.panel{background:#111827;border:1px solid #263247;padding:22px;border-radius:18px;min-height:145px;transition:transform .2s,border-color .2s}
.panel:hover{transform:translateY(-4px);border-color:#8b5cf6}
.muted{color:#9ca3af}
div.stButton>button{border-radius:11px;border:1px solid #51418b;background:linear-gradient(100deg,#6d28d9,#4f46e5);color:white;font-weight:700}
@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:translateY(0)}}
</style>''',unsafe_allow_html=True)
if "completed" not in st.session_state: st.session_state.completed=[]
if "quiz_score" not in st.session_state: st.session_state.quiz_score=0
st.sidebar.markdown("## 🐍 Py<span style='color:#a78bfa'>Learn</span>",unsafe_allow_html=True)
st.sidebar.caption("YOUR PYTHON LEARNING SPACE")
st.sidebar.markdown("---")
st.sidebar.page_link("app.py",label="🏠 Home")
st.sidebar.page_link("pages/1_Course.py",label="📚 Python Course")
st.sidebar.page_link("pages/2_Playground.py",label="💻 Code Playground")
st.sidebar.page_link("pages/3_Quizzes.py",label="🧠 Quizzes")
st.sidebar.page_link("pages/4_Practice.py",label="🎯 Practice Lab")
st.sidebar.page_link("pages/5_Progress.py",label="📈 My Progress")
st.sidebar.markdown("---")
st.sidebar.caption("Learn. Build. Repeat.")
st.markdown('''<div class="hero"><div class="eyebrow">WELCOME TO YOUR PYTHON JOURNEY</div><h1>Think in code.<br><span class="gradient">Build with Python.</span></h1><p style="color:#cbd5e1;font-size:1.08rem;max-width:650px">A clear path from your first print statement to real programming skills. Learn concepts, explore examples, practise, and track your progress.</p><span class="eyebrow">BEGINNER → ADVANCED</span></div>''',unsafe_allow_html=True)
st.write("")
st.subheader("Your learning overview")
a,b,c=st.columns(3)
a.metric("Lessons completed",len(st.session_state.completed),"Keep learning")
b.metric("Course modules","8","Beginner to advanced")
c.metric("Best quiz score",f"{st.session_state.quiz_score}%","Your saved best")
st.write("")
st.subheader("Choose your next step")
cols=st.columns(3)
items=[("📚","Explore the course","Follow the structured Python roadmap.","pages/1_Course.py"),("💻","Open the playground","Write and run your own Python code.","pages/2_Playground.py"),("🧠","Test your knowledge","Check what you have learned with quizzes.","pages/3_Quizzes.py")]
for col,(emoji,title,desc,page) in zip(cols,items):
    with col:
        st.markdown(f'<div class="panel"><div style="font-size:2rem">{emoji}</div><h3>{title}</h3><p class="muted">{desc}</p></div>',unsafe_allow_html=True)
        st.page_link(page,label="Open section →")
st.markdown('<div class="panel"><span class="eyebrow">LEARNING TIP</span><h3>Small steps create strong foundations.</h3><p class="muted">Read a lesson, type the example yourself, change something, and observe what happens.</p></div>',unsafe_allow_html=True)
