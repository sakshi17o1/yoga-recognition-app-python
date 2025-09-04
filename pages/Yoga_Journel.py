import streamlit as st
import pandas as pd
from PIL import Image
st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("https://t3.ftcdn.net/jpg/04/87/48/66/360_F_487486623_CatNgUbulZ6rOpENckeTzRfY7IzrqOKd.jpg");
        background-size: cover;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

st.title("Yoga journel")

st.header("Share your feelings after sessions")

st.subheader("Add photos or track mood")

file=st.file_uploader("Upload your photo",type=["jpg","jpeg", "png"])

if file is not None:
    image= Image.open(file)
    st.image (image,caption="Uploaded Photo",use_column_width= True )

    with open("Uploaded_photo.jpg","wb") as f:
        f.write (file.getvalue())           