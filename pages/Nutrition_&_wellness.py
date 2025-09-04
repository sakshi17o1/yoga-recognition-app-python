import streamlit as st
st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("https://www.shutterstock.com/image-photo/frame-organic-food-fresh-raw-260nw-506516848.jpg");
        background-size: cover;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

st.title("Eat better, feel better, live brighter.") 
st.header("🥗 Nutrition Ideas")

st.subheader("Meal plan for Weight loss")
st.image("https://multifit-blog.s3.ap-south-1.amazonaws.com/full/a1f1b25d-982e-4b96-a9f5-e33317ed4110.jpg")

st.subheader("Meal plan for Muscle tone")
st.image("https://i.pinimg.com/564x/b2/6e/57/b26e572097311c089765034898c0772d.jpg")

st.subheader("Meal plan for Flexibility ")
st.image("https://www.businessdailymedia.com/images/pyra.jpg")

st.subheader("Meal plan for- Stress relief")
st.image("https://www.shutterstock.com/shutterstock/photos/212454433/display_1500/stock-vector--food-for-reduce-stress-vector-infographic-elements-212454433.jpg")





