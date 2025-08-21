import google.generativeai as genai

API_KEY ="Enter Your API"
genai.configure(api_key=API_KEY)

model=genai.GenerativeModel("gemini-2.0-flash")

# chat=model.start_chat()

# print("Chat with Avo ! Type 'exit' to quit.")
    
def get_gemini_response(user_input):
    chat = model.start_chat()
    response = chat.send_message(user_input)
    return response.text

