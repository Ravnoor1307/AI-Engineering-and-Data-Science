import streamlit as st

email = st.text_input('Enter Email : ')
password = st.text_input('Enter your Password : ')
gender = st.selectbox('Select your gender',['Male','Female','Other'])

btn = st.button("Login")

if btn:
    if email == 'noor@gmail.com' and password == '12345':
        st.success('Login Successful')
        st.write(gender)
    else:
        st.error('Login Failed')

