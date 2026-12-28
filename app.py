import streamlit as st # import

def main():#main function
    st.header("The SnapClass Header")
    name = st.text_input("Enter your Name:") #for entering details

    if st.button("Submit",type="primary",key="btn1"):#for creating multiple button add key , it will get confused
        print("hi",name)

    st.markdown("""
        <div>
        <img src="https://img.magnific.com/free-vector/bird-colorful-logo-gradient-vector_343694-1365.jpg">
        <p>My logo</p>
        </div>
        <style>
        button{
            background:orange !important;
        }
        </style>
""",unsafe_allow_html=True)  #used for content , can be used as html if we add "unsafe_allow_html"
main()