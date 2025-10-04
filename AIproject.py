import streamlit as st
from google import genai #import gemini


chitti=genai.Client(api_key="AIzaSyDEDLO2jMaiz-XYNkWiXqg2XgpgIGxnRPg")#connecting genai to chitti client with api key



st.title("MY OWN GPT")


question=st.text_input("ask any questions")

if st.button("answer"):
    response=chitti.models.generate_content(
        model="gemini-2.5-flash",
        contents=question)


    st.write(response.text)
    



