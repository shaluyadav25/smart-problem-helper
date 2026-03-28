import streamlit as st

st.title("💡 Problem Helper")

problem = st.text_input("Enter your problem:")

if st.button("Get Solution"):
    if "pani" in problem.lower() or "water" in problem.lower():
        st.success("Check water supply timing or contact local authority")
        
    elif "study" in problem.lower():
        st.success("Try Pomodoro technique and avoid distractions")
        
    elif "internet" in problem.lower():
        st.success("Restart your router or check your data plan")
        
    elif "health" in problem.lower():
        st.success("Take rest and drink water, consult doctor if needed")
        
    elif "money" in problem.lower():
        st.success("Track your expenses and reduce unnecessary spending")
        
    else:
        st.warning("No solution found. Please consult someone.")