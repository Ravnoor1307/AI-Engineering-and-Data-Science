import streamlit as st
import pandas as pd
import time
# Text Utility

st.title('Startup Dashboard')

st.header('I am learning Streamlit')
st.subheader('and I am loving It')


st.write('This is a normal text')


st.markdown('''
### My Favorite Movies
- Race 3
- Avengers
- Harry Potter
 ''')


st.code('''
def foo(input):
    return foo**2
x = foo(2)
''')


st.latex('x^2 + y^2 + 2 = 0')




# Display Elements
df = pd.DataFrame({
    'name':['Noor','Ali','Raghav'],
    'marks':[50,49,48],
    'grade':['A','B','C']
})

st.dataframe(df)

st.metric('Revenue','Rs 3L','+10%')

st.json(
    {
    'name':['Noor','Ali','Raghav'],
    'marks':[50,49,48],
    'grade':['A','B','C']
}
)

st.image('unnamed.jpg')


# Sidebar

st.sidebar.title("Sidebar ka title")


col1,col2 = st.columns(2)
with col1:
    st.image('unnamed.jpg')
with col2:
    st.image('unnamed.jpg')

st.error('Login Failed')
st.success('Login Successful')
st.info('This is an info message')
st.warning('This is a warning message')




# Progress Bar

bar = st.progress(0)
for i in range(101):
    # time.sleep(0.1)
    bar.progress(i)


# Input

st.text_input('Enter your name')

st.number_input('Enter your number')

st.date_input('Enter your birth date')


# File upload
file = st.file_uploader('Upload your file : ')

if file is not None :
    df = pd.read_csv(file)
    st.dataframe(df)

    