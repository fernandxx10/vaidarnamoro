#from __init__ import *
#
#if __name__ == "__main__":
#    print("O outro executavel, burro")
#else:
#    # remove uns textos desnecessarios da resposta
#    os.environ["GRPC_VERBOSITY"] = "ERROR"
#    os.environ["GLOG_minloglevel"] = "2"
#
#    # verificador de chave da API(nao rouba minha key por favor)
#    genai.configure(api_key="AIzaSyAhifD6gwTUy_t6vd0wjaZnBhoNyVkZIMA", transport='rest')
#    # indicador de versao da Gemini AI
#    model = genai.GenerativeModel("gemini-2.0-flash")
#
#    pergunta = input()
#
#    with open("personalidade1.txt", "r") as file:
#        personalidade1 = file.read()
#    # gera a resposta com base no texto recebido
#    response1 = model.generate_content(contents=[personalidade1, pergunta])
#    answer1 = response1.text
#    print(f"\n\n{answer1}\n\n")
#
#    with open("personalidade2.txt", "r") as file:
#        personalidade2 = file.read()
#    # gera a resposta com base no texto recebido
#    response2 = model.generate_content(contents=[personalidade2, pergunta])
#    answer2 = response2.text
#    print(f"{answer2}\n\n")
#
#    with open("personalidade3.txt", "r") as file:
#        personalidade3 = file.read()
#    # gera a resposta com base no texto recebido
#    response3 = model.generate_content(contents=[personalidade3, pergunta])
#    answer3 = response3.text
#    print(f"{answer3}\n\n")
#
#    with open("personalidade4.txt", "r") as file:
#        personalidade4 = file.read()
#    # gera a resposta com base no texto recebido
#    response4 = model.generate_content(contents=[personalidade4, pergunta])
#    answer4 = response4.text
#    print(f"{answer4}\n\n")
#
#    # converte para o caracter mais próximo em ASCII
#    #output = unidecode(answer)
#    #with open("chath.txt", "+a") as file:
#    #    file.write(f"Saida:\n{output}\n\n")