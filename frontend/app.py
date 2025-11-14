import streamlit as st
import requests

st.title("Image Caption Generator")

# File uploader widget
uploaded_file = st.file_uploader("Upload an Image", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded Image", width=400)

    # Button to trigger caption generation
    if st.button("Generate Caption"):
        try:
            files = {"file": uploaded_file.getvalue()}
            # Assuming local API for caption generation
            res = requests.post("http://localhost:8000/caption/", files=files)

            # Check if the response was successful
            if res.status_code == 200:
                caption = res.json().get("caption", "Error generating caption.")
                st.subheader("Caption:")
                st.write(caption)
            else:
                st.error(f"Error: {res.status_code}. Unable to generate caption.")
        except requests.exceptions.RequestException as e:
            st.error(f"An error occurred while contacting the API: {e}")
