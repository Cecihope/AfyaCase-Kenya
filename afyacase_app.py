import streamlit as st

st.set_page_config(
    page_title="Afyacase",
    page_icon="🩺",
    layout="wide"
)

#Heading of the application
st.title("Afyacase 🩺")

st.subheader("Connecting clinical knowledge with Better Healthcare")

st.write("""
Welcome to Afyacase!

A healthcare learning and patient education platform
focused on hypertension in adults and pregnancy.
""")

st.info("Explore clinical knowledge,practise clinical cases and improve your understanding of hypertension ")


#How to navigate thwwe menu
st.sidebar.title("Afyacase Navigation")

menu=st.sidebar.radio(
    "Select a selection:",
    [
        "Home",
        "Clinical Learning",
        "Clinical Cases",
        "Knowledge Quiz",
        "Patient Education",
        "Medical Research"
    ]
)

#Displaying the selected section
if menu == "Home":
   st.header("Welcome to Afyacase")
   st.write("Your starting point for exploring hypertension.") 
elif menu == "Clinical Learning":
    st.header("Clinical Learning")
    st.write("Explore hypertension in adults and pregnancy.")
elif menu == "Clinical Topics":
    st.header("Clinical Cases")
    st.write("Let's us read")
elif menu == "Knowledge Quiz":
    st.header("Knowledge Quiz")
    st.write("Test your understanding.")
    st.code("quiz_questions")
elif menu =="Medical Research":
    st.header("Medical Research")
    st.write("Explore published hypertension research.")

st.caption("This is an educational platform ,not a substitute for professional medical advice.")


