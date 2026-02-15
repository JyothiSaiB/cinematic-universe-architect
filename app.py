import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

st.set_page_config(page_title="Cinematic Universe Architect", page_icon="🎬", layout="wide")

st.title("🎬 Cinematic Universe Architect")
st.markdown("### Expand your favorite movies into a universe! 🌌")

movie_name = st.text_input("Enter a movie name:", "Inception")

if st.button("Generate Universe", type="primary"):
    if not movie_name:
        st.error("Please enter a movie name.")
    else:
        try:
            with st.spinner(f"Architecting the universe for **{movie_name}**..."):
                # 'gemini-flash-latest' timed out (504) which means it EXISTS!
                # We just need to give it more time.
                models_to_try = [
                    'gemini-flash-latest',
                    'gemini-flash-lite-latest'
                ]
                
                # Simplified prompt for reliability
                prompt = f"""
                Act as a creative movie producer. For the movie '{movie_name}', write:
                
                *** SEQUEL ***
                (Title and Plot)

                *** SPIN-OFF ***
                (Title and Plot)

                *** DREAM CAST ***
                (3 Actors with roles)
                """
                
                response = None
                last_error = None

                # Try models one by one
                for model_name in models_to_try:
                    try:
                        st.write(f"⏳ Trying model: **{model_name}**... (this might take 30s)") 
                        model = genai.GenerativeModel(model_name)
                        # Increased timeout to 30s because the previous 10s was too short
                        response = model.generate_content(prompt, request_options={'timeout': 30})
                        if response:
                            st.success(f"Connected to {model_name}!")
                            break
                    except Exception as e:
                        # st.warning(f"Failed with {model_name}: {e}") # Hide warning to keep UI clean
                        last_error = e
                        continue
                
                if response:
                    # Display the raw response nicely
                    st.write(response.text)
                else:
                    st.error(f"Could not generate content. Last error: {last_error}")

        except Exception as e:
            st.error(f"An error occurred: {e}. \n\n**Tip:** If it hangs, the AI might be thinking too hard!")
