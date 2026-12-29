import streamlit as st
import subprocess,sys,tempfile
st.set_page_config(page_title="Code Playground | PyLearn",page_icon="💻",layout="wide")
st.title("💻 Python Code Playground")
st.caption("Write Python and run it with your local Python interpreter.")
st.warning("Run only code you wrote or understand. This executes on your own computer and is intended for learning.")
starter = "# Welcome to PyLearn!\nname = 'Python learner'\nprint('Hello,', name)\n\nfor step in range(1, 4):\n    print('Practice step', step)\n"
code=st.text_area("Your Python code",value=starter,height=300)
if st.button("▶ Run Python",type="primary"):
    try:
        with tempfile.TemporaryDirectory() as workdir:
            result=subprocess.run([sys.executable,"-I","-c",code],cwd=workdir,capture_output=True,text=True,timeout=4)
        st.subheader("Output")
        if result.stdout: st.code(result.stdout,language="text")
        if result.stderr:
            st.error("Python reported an error:")
            st.code(result.stderr,language="text")
        if not result.stdout and not result.stderr: st.info("Program finished without printed output.")
        if result.returncode==0: st.success("Program finished.")
    except subprocess.TimeoutExpired: st.error("Execution stopped because it took longer than 4 seconds.")
    except Exception as error: st.error(f"Could not run the code: {error}")
st.divider()
st.subheader("Try this challenge")
st.write("Change the loop so it prints numbers from 1 to 5.")
