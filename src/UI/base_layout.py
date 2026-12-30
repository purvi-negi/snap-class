import streamlit as st

def style_background_home():
    st.markdown("""
        <style>
            .stApp{
                background:#5865F2 !important;

            }
        </style>
        """,unsafe_allow_html=True)
def style_background_dashboard():
    st.markdown("""
        <style>
            .stApp{
                background:#E0E3FF !important;

            }
        </style>
        """,unsafe_allow_html=True)
def style_base_layout():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&family=Outfit:wght@100..900&display=swap');
        /* Hide title bar of streamlit */

        #MainMenu , header, footer{
            visibility:hidden;
        }
        .block-container{
            padding-top:1.5rem !important;
        }
        h1{
            font-family:'Climate  Crisis', sans-serif !important;
        }
        </style>
        """,unsafe_allow_html=True)