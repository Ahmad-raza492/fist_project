import streamlit as st
import pandas as pd
import numpy as np

# title of the application # import component
st.sidebar.header("user settings")
user_name = st.sidebar.text_input("Enter your name: ","Ahmad")
goal = st.sidebar.selectbox("today target:",["learn coding","complete project","think new idea"])
# Header and welcom 
st.write(f"{user_name} growth portal")
st.write(f"welcome back! today focus is on: **{goal}** ")
# information box Motivation
st.info("success is the sum of samll effort, repeated day in and day out.")
# interactive slider progress tracking
progress = st.slider("how much work is complete today?",0,100,30)
st.write(f"Great job! you have reached **{progress}%** of your daily goal.")
#Action button complete trigger
if st.button("Mark Day as complete"):
    st.success("Congratulation! keep up the momentum for tomorrow.")
#Data Display Weekly plan table
st.write("---")
st.subheader("your Weekly Roadmap")
data = {'Day':['Monday','wednesday','friday'],
       'topic':['python syntax','streamlit widgets','live Hosting'],
       'status':['complete','In progress','upcoming']
        }
df = pd.DataFrame(data)
st.table(df)




