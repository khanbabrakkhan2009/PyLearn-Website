import streamlit as st
st.set_page_config(page_title="Python Course | PyLearn",page_icon="📚",layout="wide")
st.title("📚 Python Course")
st.caption("A structured roadmap from the fundamentals to advanced concepts.")
if "completed" not in st.session_state: st.session_state.completed=[]
lessons=[
("01 · Getting started","Learn what Python is and run your first program.",'print("Hello, PyLearn!")',"Python is beginner-friendly. print() displays information."),
("02 · Variables and data types","Store information and understand common types.",'name="Alex"\nage=16\nheight=1.72\nactive=True\nprint(type(name),type(age),type(height),type(active))',"str stores text, int whole numbers, float decimals, and bool True or False."),
("03 · Operators and input","Use arithmetic, comparisons, logic, and input.",'a=12\nb=4\nprint(a+b)\nprint(a>b)\nname=input("Your name: ")\nprint("Welcome",name)',"Operators perform actions. input() reads text from the user."),
("04 · Decisions and loops","Choose actions and repeat instructions.",'score=78\nif score>=80:\n    print("Excellent")\nelif score>=50:\n    print("Passed")\nelse:\n    print("Keep practising")\nfor n in range(1,4):\n    print(n)',"if/elif/else make decisions. Loops repeat code. Indentation matters."),
("05 · Collections","Learn lists, tuples, sets, and dictionaries.",'colours=["blue","purple","cyan"]\ncolours.append("green")\nprint(colours[0])\nstudent={"name":"Alex","level":"Beginner"}\nprint(student["name"])',"Lists are changeable; tuples are immutable; sets keep unique values; dictionaries store key-value pairs."),
("06 · Functions and modules","Create reusable functions and import modules.",'def greet(name):\n    return f"Hello, {name}!"\nprint(greet("Alex"))\nimport math\nprint(math.sqrt(81))',"Functions package reusable instructions. def defines a function and import loads a module."),
("07 · Files and errors","Read/write files and handle expected errors.",'with open("notes.txt","w",encoding="utf-8") as file:\n    file.write("Learning Python!")\ntry:\n    number=int("42")\n    print(number)\nexcept ValueError:\n    print("Invalid number")',"with safely manages a file. try/except handles selected errors."),
("08 · Object-oriented Python","Understand classes, objects, attributes, and methods.",'class Student:\n    def __init__(self,name):\n        self.name=name\n    def introduce(self):\n        print(f"My name is {self.name}")\nlearner=Student("Alex")\nlearner.introduce()',"A class is a blueprint; an object is an instance. Attributes store data and methods define behaviour.")
]
for title,summary,code,explain in lessons:
    with st.expander(title):
        st.write(summary)
        st.code(code,language="python")
        st.info(explain)
        if st.button("Mark lesson complete",key=title):
            if title not in st.session_state.completed: st.session_state.completed.append(title)
            st.success("Lesson marked complete.")
st.info("Advanced next steps: comprehensions, generators, decorators, APIs, testing, packages, databases, and projects.")
