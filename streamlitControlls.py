import streamlit as st
import pandas as pd



st.title ("hello , streamlit")
st.write ("this is the streamlit app")
st.text ("enter your name")
name = st.text_input("enter your name ")
if st.button("greet"):
    st.success(f"hello , {name}!")
    
   
upload_file = st.file_uploader("upload a CSV  file " , type ='csv') 
if upload_file:
    df = pd.read_csv(upload_file)
    st.dataframe(df)

st.header("this is a header")
st.subheader("this is subheader")
st.markdown("this is markdown")
st.code("this is code")
st.text_input("tis is text input")
st.text_area("this is thext area ")
st.number_input("this is number input ")
st.slider("select a range " , 0 , 100 , (25 , 75))
st.selectbox('select a number' , [1,2,3,4,5])
st.multiselect('select multiple numbers' , [1,2,3,4,5])
st.radio('select a number' , [1,2,3,4,5])
st.checkbox('check this box')

option = st.radio('select an option' , ['option 1' , 'option 2' , 'option 3'])
if option == 'option 1':
    st.write('you selected option 1')
elif option == 'option 2':
    st.write('you selected option 2')
elif option == 'option 3':
    st.write('you selected option 3')
    
with st.form("my_form"):
    st.write("this is my form")
    name = st.text_input("enter your name")
    age = st.number_input("enter your age" , 0 , 100)
    submit_button = st.form_submit_button("submit")
    if submit_button:
        st.success(f"hello , {name}! you are {age} years old.")