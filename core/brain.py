from google import genai

from config import GEMINI_API_KEY

from logger import log_event


client = genai.Client(
    api_key=GEMINI_API_KEY
)


def ask_ai(prompt):

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        if not response:
            return (
                "I'm not getting a response "
                "right now."
            )

        text = response.text

        if not text:
            return (
                "I couldn't generate a response "
                "at the moment."
            )

        return text.strip()

    except Exception as e:

        error_message = str(e)

        log_event(
            f"Gemini Error: {error_message}"
        )

        # Rate limit / overload handling
        if "503" in error_message:

            return (
                "I'm experiencing high traffic "
                "right now. Please try again "
                "in a moment."
            )

        # API key issues
        if "API_KEY" in error_message.upper():

            return (
                "There's an issue with the AI "
                "configuration."
            )

        # Generic fallback
        return (
            "I'm having trouble reaching "
            "the AI service right now."
        )