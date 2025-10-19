"""
Gemini API utilities and setup
"""
import os
import google.generativeai as genai


def setup_gemini_api() -> bool:
    """
    Configure Gemini API and return success status
    
    Returns:
        True if API configured successfully, False otherwise
    """
    genai_api_key = os.environ.get("GENAI_API_KEY", "")
    if not genai_api_key:
        print("Warning: GENAI_API_KEY not set. Using fallback formation detection.")
        return False
    
    try:
        genai.configure(api_key=genai_api_key)
        return True
    except Exception as e:
        print(f"Failed to configure Gemini API: {e}")
        return False


def test_gemini_connection() -> bool:
    """
    Test if Gemini API is working
    
    Returns:
        True if connection successful, False otherwise
    """
    try:
        model = genai.GenerativeModel("gemini-2.0-flash-exp")
        response = model.generate_content("Hello, are you working?")
        return True
    except Exception as e:
        print(f"Gemini API test failed: {e}")
        return False
