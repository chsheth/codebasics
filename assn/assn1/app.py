import streamlit as st
import pandas as pd
import numpy as np
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

def create_workout_plan(d:dict):
    user_prompt = f"Create a personalized workout plan for {d['name']}, who is in the age group {d['age_group']}, \
    with the fitness goal of {d['fitness_goal']} and experience level of {d['experience_level']}. The plan \
    should be for {d['days_per_week']} days per week. The user has access to {d['equipment_access']}. The user has provided the following information: \
    {d['misc']} and this needs to be critically accounted for. " 
    try:
        chat_completion = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": "You are a fitness expert and personal trainer. You will create a personalized workout plan based user provided parameters."},
                {"role": "user", "content": user_prompt}
            ]
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        st.error(f"An error occurred: {e}")
        return None

st.title("Workout Plan Generator")
st.write("Created by: CS")
st.write("Welcome! This is a simple one-page app built entirely in Python. " \
"The purpose of this app is to recommend personalized workout plans based on your fitness level and goals.")


st.header("Select Parameters")

name=st.text_input("Enter your name")
age_group=st.selectbox("Select your age group", ['18-25', '26-35', '36-45', '46-55', '56+'])
fitness_goal=st.selectbox("Select your fitness goal", ['Build muscle', 'Lose fat', 'General fitness', 
                                                       'Improve endurance'])
experience_level=st.selectbox("Select your experience level", ['Beginner', 'Intermediate', 'Advanced'])
days_per_week=st.slider("Select the number of days you are available to working out per week", 1, 7, 3) 
equipment_access=st.multiselect('Select your equipment access', ['No equipment', 'Home dumbbells', 'Full gym'], 
                                default=['No equipment'])
misc=st.text_input("Any injuries or limitations? (Optional - e.g., injuries, preferences, etc.)")

d = {'name': name, 'age_group': age_group, 'fitness_goal': fitness_goal, 'experience_level': experience_level, 
      'days_per_week': days_per_week, 'equipment_access': equipment_access, 'misc': misc}
#### confirm the input parameters
st.write("Your input parameters are:")
st.write(f'Age group: {d["age_group"]}')
st.write(f'Fitness goal: {d["fitness_goal"]}')
st.write(f'Experience level: {d["experience_level"]}')
st.write(f'Days per week: {d["days_per_week"]}')
st.write(f'Equipment access: {d["equipment_access"]}')
st.write(f'Any other information: {d["misc"]}')
#### generate the plan
st.write("Click the button below to generate your personalized workout plan based on the parameters you selected.")
if st.button("Generate Workout Plan"):
    with st.spinner("Generating your personalized workout plan..."):
        st.session_state.plan = create_workout_plan(d)

#### show and download button
if st.session_state.get("plan"):
    st.subheader("Your Personalized Workout Plan")
    st.markdown(st.session_state.plan)
    if st.download_button("Download Workout Plan", st.session_state.plan, file_name="workout_plan.md"):
        st.write("Your workout plan has been downloaded successfully!")
