import streamlit as st
import os

st.title('User Info')
st.image(os.path.join(os.getcwd(), 'static', '659918151797113486.jpg'))

with st.form(key='user_info'):
    name = st.text_input('Enter your name:')
    age = st.number_input('Enter your age:',min_value=1, max_value=100)

    print(name, age)
    st.balloons()
    st.form_submit_button()