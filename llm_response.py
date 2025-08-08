import google.generativeai as genai

genai.configure(api_key="AIzaSyBeWqpZGyi6y577gQI3FJgQ5_Z-6m_k9Xw")

model=genai.GenerativeModel(model_name="gemini-2.0-flash")

def generate_response(message):
    try:
        response=model.generate_content(message)
        return response.text
    except:
        return "I am here for you. Tell me more."
