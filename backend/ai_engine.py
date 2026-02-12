import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("AIzaSyAJFZ4mEQpe62PXIN9cmyvBMw6nsClZ38g"))
model = genai.GenerativeModel('gemini-1.5-flash')

def generate_verification_quiz(skill_name: str):
    prompt = f"Generate 3 difficult technical multiple-choice questions for {skill_name}. Return in JSON format."
    response = model.generate_content(prompt)
    return response.text