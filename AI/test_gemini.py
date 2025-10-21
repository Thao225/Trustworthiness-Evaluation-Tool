import google.generativeai as genai
genai.configure(api_key="AIzaSyC9JM6Fw5c_Qu8Xw7fMwARaK9Txri9-Snk")

model = genai.GenerativeModel("gemini-2.5-flash")
response = model.generate_content("Xin chào Gemini!")

print(response.text)

# for m in genai.list_models():
#     print(m.name)