import streamlit as st
st.set_page_config(page_title="Practice Lab | PyLearn",page_icon="🎯",layout="wide")
st.title("🎯 Practice Lab")
st.caption("Build confidence by solving small programming challenges.")
tasks=[
("Beginner · Personal greeting","Create a variable called name and print a greeting.",'name = "Sam"\nprint("Hello,", name)'),
("Beginner · Simple addition","Create two number variables and print their sum.","first = 8\nsecond = 5\nprint(first + second)"),
("Intermediate · Even or odd","Use modulo to check whether a number is even.","number = 14\nif number % 2 == 0:\n    print('Even')\nelse:\n    print('Odd')"),
("Intermediate · Count with a loop","Print numbers from 1 through 5.","for number in range(1, 6):\n    print(number)"),
("Intermediate · Function","Write a function that returns a greeting.","def greet(name):\n    return f'Welcome, {name}!'\nprint(greet('Sam'))")
]
for title,task,solution in tasks:
    with st.expander(title):
        st.write(task)
        st.markdown("**One possible solution**")
        st.code(solution,language="python")
        st.caption("Try solving it yourself in the Code Playground first.")
        st.page_link("pages/2_Playground.py",label="Open Code Playground →")
