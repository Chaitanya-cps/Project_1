import numpy as np
import pandas as pd 
import seaborn as sns
import matplotlib.pylab as plt
import streamlit as st

st.markdown("##### The Ravin Group Of Infrastructure")
st.markdown('# ***HOTEL ORANGE AND RESTRO***')
st.image('avan.png')
st.markdown('#### *A cosy welcoming atmosphere with good music, great food, ambiance, and yes of course a new kind of trend .*')
st.markdown('### Timing')
st.markdown('* 10 am to 2am')


df=pd.read_csv('food_dataset.csv')
se=pd.read_csv('set2.csv')
Home=st.sidebar.radio("Slider",['Home','About',"Menu","Contact",'Feedback'])

if Home=='About':
        st.header('About us:')
        st.write("Use our hotel menu templates to provide your guest with a full suite of room service options. Easily create a single brand look for every meal. All updates to items and prices can be made quickly online. It's the ultimate in control and convenience for your staff.")

if Home=='Menu':
    st.header('menu of HOTEL ORANGE')
    

    if st.checkbox('Starters'):
        st.markdown(df.head(9).to_html(index=False), unsafe_allow_html=True)

    if st.checkbox('Bevrages'):
        st.markdown(se.tail(5).to_html(index=False), unsafe_allow_html=True)


    if st.checkbox('Kids Items'):
        st.markdown(se.head(3).to_html(index=False), unsafe_allow_html=True)

    if st.checkbox("siders"):
         st.markdown(df.tail(6).to_html(index=False), unsafe_allow_html=True)

if Home=='Contact':
    st.header('we are available on:')
    st.markdown('* insta-> abc_hotel.orange')
    st.markdown('* whatsapp-> 000700070')
    st.markdown('* email-> abc@gmail.com')

if Home=="Feedback":
    if st.text_input('Pleas Gave Feedback To us'):
        if st.button('submit'):
            st.success("thankyou for feedback")
            st.balloons()

               
     
          
   
