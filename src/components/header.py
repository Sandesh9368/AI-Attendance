import streamlit as st


def header_home():

    logo_url = "https://i.ibb.co/7MsjgJp/Gemini-Generated-Image-totr4ctotr4ctotr.png"
    
    st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px; margin-top:50px">
            <img src='{logo_url}' style='height:100px;border-radius:23%' />
            <h1 style='text-align:center; color:#ffffff'>AI-Attendance</h1>
        </div>   
                
                """, unsafe_allow_html=True)


def header_dashboard():

    logo_url = "https://i.ibb.co/7MsjgJp/Gemini-Generated-Image-totr4ctotr4ctotr.png"

    st.markdown(f"""
        <div style="display:flex; align-items:center; justify-content:center; gap:10px">
            <img src='{logo_url}' style='height:85px;border-radius:23%;margin-top:10px' />
            <h2 style='text-align:left; color:#F4F7FA'>AI-Attendance</h2>
        </div>   
                
                """, unsafe_allow_html=True)