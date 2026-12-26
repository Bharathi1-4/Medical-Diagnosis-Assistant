import streamlit as st

st.title("Medical Diagnosis Assistant")
st.write("Enter your symptoms to get possible disease prediction")

symptoms = st.text_input("Enter symptoms (comma separated)", "fever, cough")

if st.button("Predict Disease"):
    s = symptoms.lower()
    if "fever" in s and "cough" in s:
        st.success("Possible Disease: Viral Flu")
    elif "headache" in s:
        st.success("Possible Disease: Migraine")
    elif "stomach" in s:
        st.success("Possible Disease: Gastritis")
    else:
        st.warning("Please consult a doctor for accurate diagnosis")
    st.info("This is for educational purpose only, not medical advice.")
