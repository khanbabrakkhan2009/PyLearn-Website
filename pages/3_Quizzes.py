import streamlit as st
st.set_page_config(page_title="Quizzes | PyLearn",page_icon="🧠",layout="wide")
st.title("🧠 Python Knowledge Check")
st.caption("Answer all questions, then submit to see your result.")
questions=[
("Which function displays text in Python?",["show()","print()","write()","display()"],1,"print() sends values to the output."),
("Which type stores True or False?",["str","int","bool","float"],2,"bool is Python's Boolean type."),
("Which symbol starts a single-line comment?",["//","#","<!--","**"],1,"Python comments begin with #."),
("Which keyword defines a function?",["function","make","def","fun"],2,"Use def followed by the function name."),
("What does len() return?",["A value's length","Its data type","Its memory address","Its largest item"],0,"len() returns the number of items.")
]
with st.form("quiz"):
    answers=[]
    for i,(q,opts,correct,explain) in enumerate(questions):
        st.markdown(f"**{i+1}. {q}**")
        answers.append(st.radio("Select one:",opts,key=f"q{i}",index=None,label_visibility="collapsed"))
    submitted=st.form_submit_button("Submit answers")
if submitted:
    if any(x is None for x in answers): st.warning("Please answer every question.")
    else:
        score=sum(x==opts[correct] for x,(_,opts,correct,_) in zip(answers,questions))
        percent=round(score/len(questions)*100)
        st.session_state.quiz_score=max(st.session_state.get("quiz_score",0),percent)
        st.success(f"You scored {score} out of {len(questions)} ({percent}%).")
        for i,((q,opts,correct,explain),answer) in enumerate(zip(questions,answers)):
            st.markdown(("✅" if answer==opts[correct] else "❌")+f" **Question {i+1}: {opts[correct]}** — {explain}")
