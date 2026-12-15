from __init__ import *

# remove uns textos desnecessarios da resposta
os.environ["GRPC_VERBOSITY"] = "ERROR"
os.environ["GLOG_minloglevel"] = "2"
# verificador de chave da API(nao rouba minha key por favor)
client = genai.Client(api_key="AIzaSyAhifD6gwTUy_t6vd0wjaZnBhoNyVkZIMA")
# indicador de versao da Gemini AI
#model_name = "gemini-3-flash-preview"
#model_name = "gemini-2.5-flash"
model_name = "gemini-2.5-flash-lite"


# Variáveis globais para armazenar as respostas
answer1 = ""
answer2 = ""
answer3 = ""
answer4 = ""

# Função auxiliar que será rodada em paralelo (Thread)
def processar_resposta(arquivo, prompt, indice):
    try:
        # Tenta abrir o arquivo com encoding utf-8
        with open(arquivo, "r", encoding="utf-8") as file:
            texto_personalidade = file.read()
    except:
        # Fallback
        with open(arquivo, "r") as file:
            texto_personalidade = file.read()
    
    # Chama a API
    response = client.models.generate_content(
        model=model_name,
        contents=[texto_personalidade, prompt]
    )

    # --- NOVO CÓDIGO DE MEMÓRIA AQUI ---
    # Define o nome do arquivo baseado no indice (ex: memoria1.txt)
    nome_arquivo_memoria = f"memoria{indice}.txt"
    
    try:
        # Usa "a" (append) para adicionar ao final do arquivo sem apagar o que já existe
        with open(nome_arquivo_memoria, "+a", encoding="utf-8") as file:
            # Usamos a variável 'prompt' que é o argumento da função com a pergunta
            file.write(f"\nPergunta:\n{prompt}\nResposta:\n{response.text}\n-------------------\n")
    except Exception as e:
        print(f"Erro ao salvar memória no {nome_arquivo_memoria}: {e}")
    
    # Limpeza de caracteres Markdown
    texto_limpo = response.text
    for char in ["*", "#", "`", "_"]:
        texto_limpo = texto_limpo.replace(char, "")

    # Salva na variável global correspondente
    global answer1, answer2, answer3, answer4
    if indice == 1: answer1 = texto_limpo
    elif indice == 2: answer2 = texto_limpo
    elif indice == 3: answer3 = texto_limpo
    elif indice == 4: answer4 = texto_limpo

def pergunta():
    if ctk.question_label.get() == "":
        pass
    else: 
        ctk.answer_label.configure(text="Gerando respostas... aguarde.")
        
        # Reseta as cores das imagens para transparente antes de começar
        ctk.image1l.configure(fg_color="transparent")
        ctk.image2l.configure(fg_color="transparent")
        ctk.image3l.configure(fg_color="transparent")
        ctk.image4l.configure(fg_color="transparent")
        
        texto_pergunta = ctk.question_label.get()
        
        # Cria as 4 Threads para rodarem simultaneamente
        t1 = threading.Thread(target=processar_resposta, args=("personalidade1.txt", texto_pergunta, 1))
        t2 = threading.Thread(target=processar_resposta, args=("personalidade2.txt", texto_pergunta, 2))
        t3 = threading.Thread(target=processar_resposta, args=("personalidade3.txt", texto_pergunta, 3))
        t4 = threading.Thread(target=processar_resposta, args=("personalidade4.txt", texto_pergunta, 4))

        # Inicia o processamento paralelo
        t1.start()
        t2.start()
        t3.start()
        t4.start()

        # O programa aguarda aqui até as 4 terminarem (pode travar levemente a tela, é normal neste modelo simples)
        t1.join()
        t2.join()
        t3.join()
        t4.join()

        # Atualiza a interface (habilita botões) e limpa o texto de "aguarde"
        ctk.answer_label.configure(text="")
        ctk.image1l.configure(state="normal")
        ctk.image2l.configure(state="normal")
        ctk.image3l.configure(state="normal")
        ctk.image4l.configure(state="normal")
    
# funções para atualizar a resposta
def respostaIA1():
    ctk.image1l.configure(fg_color="white")
    ctk.image2l.configure(fg_color="transparent")
    ctk.image3l.configure(fg_color="transparent")
    ctk.image4l.configure(fg_color="transparent")
    ctk.answer_label.configure(text=answer1)
    ctk.answer_frame._parent_canvas.yview_moveto(0.0)

def respostaIA2():
    ctk.image1l.configure(fg_color="transparent")
    ctk.image2l.configure(fg_color="white")
    ctk.image3l.configure(fg_color="transparent")
    ctk.image4l.configure(fg_color="transparent")
    ctk.answer_label.configure(text=answer2)
    ctk.answer_frame._parent_canvas.yview_moveto(0.0)

def respostaIA3():
    ctk.image1l.configure(fg_color="transparent")
    ctk.image2l.configure(fg_color="transparent")
    ctk.image3l.configure(fg_color="white")
    ctk.image4l.configure(fg_color="transparent")
    ctk.answer_label.configure(text=answer3)
    ctk.answer_frame._parent_canvas.yview_moveto(0.0)

def respostaIA4():
    ctk.image1l.configure(fg_color="transparent")
    ctk.image2l.configure(fg_color="transparent")
    ctk.image3l.configure(fg_color="transparent")
    ctk.image4l.configure(fg_color="white")
    ctk.answer_label.configure(text=answer4)
    ctk.answer_frame._parent_canvas.yview_moveto(0.0)

ctk = customtkinter.CTk()

w = 1054 # largura desejada da janela
h = 690 # altura desejada da janela

# calcula as medidas da tela
ws = ctk.winfo_screenwidth()
hs = ctk.winfo_screenheight()

# calcula aonde a janela irá aparecer
x = int((ws-w)/2)
y = int((hs-h)/2)

# configuração padrão da janela
ctk.title("")
ctk.geometry(f'{w}x{h}+{x}+{y}')
ctk.resizable(False, False)

# configuração do layout
ctk.grid_columnconfigure(0, weight=1)
ctk.grid_rowconfigure(0, weight=0)
ctk.grid_rowconfigure(1, weight=0)
ctk.grid_rowconfigure(2, weight=0)

# frames da pergunta
ctk.question_frame = customtkinter.CTkFrame(ctk, corner_radius=15)
ctk.question_frame.grid(row=0, column=0, padx=(10, 10), pady=(10, 10), sticky="nsew")
ctk.question_frame.grid_columnconfigure(0, weight=1)
ctk.question_frame.grid_columnconfigure(1, weight=0)
ctk.question_frame.grid_rowconfigure(0, weight=1)

# frames da imagem
ctk.image_frame = customtkinter.CTkFrame(ctk)
ctk.image_frame.grid(row=1, column=0, padx=(5, 5), pady=(5, 5), sticky="nsew")
ctk.image_frame.grid_columnconfigure([0, 1, 2, 3], weight=1)
ctk.image_frame.grid_rowconfigure(0, weight=1)

# frames da resposta
ctk.answer_frame = customtkinter.CTkScrollableFrame(ctk, corner_radius=15)
ctk.answer_frame.grid(row=2, column=0, padx=(10, 10), pady=(10, 10), sticky="nsew")
ctk.answer_frame.grid_columnconfigure(0, weight=1)
ctk.answer_frame.grid_rowconfigure(0, weight=1)

# texto da pergunta
ctk.question_label = customtkinter.CTkEntry(ctk.question_frame, justify="center", font=customtkinter.CTkFont(family= "Arial", size=18, weight="bold"), text_color="#ffffff")
ctk.question_label.grid(column=0, row=0, sticky="nsew")
ctk.question_button = customtkinter.CTkButton(ctk.question_frame, text="Perguntar", command=lambda:pergunta(), fg_color="transparent", hover_color="#808080", anchor="center", width=100, height=40, font=customtkinter.CTkFont(family= "Arial", size=14, weight="bold"), text_color="#ffffff")
ctk.question_button.grid(column=1, row=0, sticky="nsew")

# imagens
ctk.image1 = customtkinter.CTkImage(Image.open("1.jpg"), size=(256, 384))
ctk.image1l = customtkinter.CTkButton(ctk.image_frame, state="disabled", image=ctk.image1, text="", command=lambda:respostaIA1(), fg_color="transparent", hover_color="white", anchor="center", width=256, height=400)
ctk.image1l.grid(column=0, row=0, sticky="nsew")
ctk.image2 = customtkinter.CTkImage(Image.open("2.jpg"), size=(256, 384))
ctk.image2l = customtkinter.CTkButton(ctk.image_frame, state="disabled", image=ctk.image2, text="", command=lambda:respostaIA2(), fg_color="transparent", hover_color="white", anchor="center", width=256, height=400)
ctk.image2l.grid(column=1, row=0, sticky="nsew")
ctk.image3 = customtkinter.CTkImage(Image.open("3.jpg"), size=(256, 384))
ctk.image3l = customtkinter.CTkButton(ctk.image_frame, state="disabled", image=ctk.image3, text="", command=lambda:respostaIA3(), fg_color="transparent", hover_color="white", anchor="center", width=256, height=400)
ctk.image3l.grid(column=2, row=0, sticky="nsew")
ctk.image4 = customtkinter.CTkImage(Image.open("4.jpg"), size=(256, 384))
ctk.image4l = customtkinter.CTkButton(ctk.image_frame, state="disabled", image=ctk.image4, text="", command=lambda:respostaIA4(), fg_color="transparent", hover_color="white", anchor="center", width=256, height=400)
ctk.image4l.grid(column=3, row=0, sticky="nsew")

# texto da resposta
ctk.answer_label = customtkinter.CTkLabel(ctk.answer_frame, text="", wraplength=int(950), justify="left", font=customtkinter.CTkFont(family= "Arial", size=14, weight="bold"))
ctk.answer_label.grid(padx=(10, 10), pady=(10, 10), sticky="nsew")

ctk.mainloop()