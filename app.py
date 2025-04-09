import streamlit as st
from translation import translate, LANGUAGES

# Main function for the app
def main():
    # Set page title and description
    st.title("Multilingual Translation App")
    st.write("Translate text for multilingual support (e.g., chatbots or customer service).")

    # Dropdowns for selecting languages
    source_lang = st.selectbox("Source Language", list(LANGUAGES.keys()), index=0)
    target_lang = st.selectbox("Target Language", list(LANGUAGES.keys()), index=1)
    
    # Text input area
    user_input = st.text_area("Input Text", placeholder="Enter text to translate...", height=150)

    # Translate button
    if st.button("Translate"):
        if user_input:
            # Show a spinner while translating
            with st.spinner("Translating..."):
                try:
                    # Call the translate function from translation.py
                    result = translate(user_input, source_lang, target_lang)
                    st.success("Translated Text:")
                    st.write(result)
                    
                    # Show footer only after translation
                    st.markdown("""
                        <p style="font-size: small; color: grey; text-align: center;">
                            Developed By: Krishna Prakash
                            <a href="https://www.linkedin.com/in/krishnaprakash-profile/" target="_blank">
                                <img src="https://img.icons8.com/ios-filled/30/0077b5/linkedin.png" alt="LinkedIn" style="vertical-align: middle; margin: 0 5px;"/>
                            </a>
                        </p>
                    """, unsafe_allow_html=True)
                except Exception as e:
                    # Show error if translation fails
                    st.error(f"Translation failed: {str(e)}")
        else:
            # Warn if no text is entered
            st.warning("Please enter text to translate!")

# Run the app
if __name__ == "__main__":
    main()