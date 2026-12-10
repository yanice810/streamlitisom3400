import streamlit as st

st.title("Basic Web Calculator")

num1=st.number_input("Please type number 1", value=0.0)
num2=st.number_input("Please type number 2", value=0.0)  

operations= st.selectbox("PLease Choose Method", ["Add", "Subtract", "Multiply", "Divide"])

if st.button("Submit"):
  if operations == "Add":
    results = num1 + num2
  elif operations == "Subtract":
    results = num1-num2
  elif operations == "Multiply":
    results = num1*num2
  elif operations == "Divide":
    results == num1/ num2
    if num2 != 0 else:
      st.write("Error")

  st.success(f"Results: {results}")
