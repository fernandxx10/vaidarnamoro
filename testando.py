from google import genai

client = genai.Client(api_key="AIzaSyAhifD6gwTUy_t6vd0wjaZnBhoNyVkZIMA")

pergunta = "Conte uma história com 9 palavras."

response = client.models.generate_content(
    model='gemini-2.5-flash-lite',
    contents=pergunta
)
print(response.text)

with open("memoria1.txt", "+a") as file:
            file.write(f"\nPergunta:\n{pergunta}\nResposta:\n{response.text}\n")