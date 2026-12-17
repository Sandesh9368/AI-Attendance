import streamlit as st



def style_background_home():

    st.markdown("""
        <style>

                .stApp {
                    background: #080A0F !important;
                }

                .stApp div[data-testid="stColumn"]{
                    margin-top: 0rem !important;
                    background-color:#151A22 !important;
                    padding:1.5rem !important;
                    padding-left:5.0rem !important;
                    border-radius: 5rem !important;
                    border: 1px solid #252D38 !important;
                    }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #080A0F !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
    st.markdown("""
        <style>
            :root {
                --app-font: Inter, "Segoe UI", Arial, sans-serif;
            }

            html, body, .stApp, input, textarea, select {
                font-family: var(--app-font) !important;
            }
                
            .block-container {
                padding-top:1rem !important;
                width: 100% !important;
                height: 100% !important;

            }

            h1 {
                font-family: var(--app-font) !important;
                font-size: 2.5rem !important;
                font-weight: 700 !important;
                line-height:1.2 !important;
                margin-top:1.5rem !important;
                color: #05AD98 !important;
            }
                

            h2 {
                font-family: var(--app-font) !important;
                font-size: 1.65rem !important;
                font-weight: 600 !important;
                line-height:1.25 !important;
                margin-bottom:0rem !important;
                color: #F4F7FA !important;
            }
                
            h3, h4, p {
                font-family: var(--app-font) !important;
            }

            h3, h4 {
                font-weight: 600 !important;
            }

            button p {
                font-family: var(--app-font) !important;
                font-weight: 600 !important;
            }
                

            button{
                border-radius: 1.5rem !important;
                background-color: #05AD98 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: #14BDB2 !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button:hover{
                transform :scale(1.05)}
        </style>  

                """
            ,unsafe_allow_html=True)