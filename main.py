import streamlit as st
import time

st.title("Streamlit Demo")

name = st.text_input("Enter your name")
age = st.slider("Select your age", 0, 100, 25)
occupation = st.selectbox("Select your occupation", ["Student", "Engineer", "Doctor", "Other"])
hobbies = st.multiselect("Select your hobbies", ["Reading", "Sports", "Music", "Travel"])
bio = st.text_area("Tell us about yourself")
submit_button = st.button("Submit", key="submit_button")
if submit_button:
  bar =  st.progress(0)
  for i in range(100):
    time.sleep(0.05)
    bar.progress(i+1)
  st.balloons()
  st.success("Form submitted successfully!")
  st.write("Name:", name)
  st.write("Age:", age)
  st.write("Occupation:", occupation)
  st.write("Hobbies:", ", ".join(hobbies))