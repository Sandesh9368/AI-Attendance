import streamlit as st
def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <div style="background:#151A22; border-left: 8px solid #EB459E; padding:25px; border-radius: 20px; border: 1px solid #303844; margin-bottom:20px;">
        <h3 style="margin:0; color: #F4F7FA; font-size: 1.5rem ">{name}</h3>
        <p style="color:#A9B4C0; margin:10px 0;">Code : <span style="background:#263347; color:#9DBBFF; padding:2px 8px; border-radius:5px;">{code} </span> | Section : {section}</p>
        
        """
    
    if stats:
        html+= """
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
        """
        for icon, label, value in stats:
            html+= f'<div style="background: #20302F; color:#E6F4F1; padding:5px 12px; border-radius:12px; font-size:0.9rem">{icon} <b>{value}</b> {label} </div>'
        
        html+= "</div>"

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()