import streamlit as st
st.set_page_config(page_title="My Progress | PyLearn",page_icon="📈",layout="wide")
st.title("📈 My Learning Progress")
st.caption("A simple overview of your learning activity in this session.")
completed=st.session_state.get("completed",[])
score=st.session_state.get("quiz_score",0)
st.metric("Lessons completed",f"{len(completed)} / 8")
st.progress(min(len(completed)/8,1.0))
st.metric("Best quiz score",f"{score}%")
st.subheader("Completed lessons")
if completed:
    for lesson in completed: st.success(lesson)
else: st.info("Your completed lessons appear here. Open the course and mark a lesson complete.")
st.caption("Progress is stored in the current Streamlit session and resets when the session restarts. Permanent account-based tracking is not included.")
