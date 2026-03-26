import streamlit as st
st.title("User Registration Form")

with st.form("registration_form"):
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    age = st.number_input("Age", min_value=1, max_value=100)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    agree = st.checkbox("I agree to the terms and conditions")

    submit = st.form_submit_button("Register")

if submit:
    if not name or not email or not password:
        st.error("Please fill all required fields!")
    elif not agree:
        st.warning("You must agree to the terms!")
    else:
        st.success("Registration Successful 🎉")
        st.write("### User Details")
        st.write(f"Name: {name}")
        st.write(f"Email: {email}")
        st.write(f"Age: {age}")
        st.write(f"Gender: {gender}")