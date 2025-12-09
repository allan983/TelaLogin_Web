import tkinter as tk
from tkinter import messagebox, filedialog
import sqlite3


def conectar_banco():
    conexao = sqlite3.connect("usuarios_db")
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuario (
            id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            sobrenome TEXT,
            senha TEXT,
            email TEXT UNIQUE     
        )
    """)
    conexao.commit()
    return conexao


conexao = conectar_banco()
cursor = conexao.cursor()

THEME_BG = "#0f0103"
THEME_FG = "#E0E0E0"
THEME_ENTRY_BG = "#2A2A3A"
THEME_BTN_BG = "#3A3A3A"
THEME_BTN_HOVER = "#505050"
FONT_DEFAULT = ("Roboto", 12)
FONT_TITLE = ("Roboto", 20, "bold")


def criar_entry(parent, texto, show=None):
    tk.Label(parent, text=texto, font=FONT_DEFAULT, bg=THEME_BG, fg=THEME_FG).pack(pady=(10, 2))
    entry = tk.Entry(parent, font=FONT_DEFAULT, bg=THEME_ENTRY_BG, fg=THEME_FG,
                     insertbackground=THEME_FG, relief="flat", bd=2)
    entry.pack(pady=5, ipadx=5, ipady=5, fill="x")

    def on_focus_in(event):
        event.widget.config(highlightbackground="#4CAF50", highlightcolor="#4CAF50", highlightthickness=2)

    def on_focus_out(event):
        event.widget.config(highlightbackground="#555570", highlightcolor="#555570", highlightthickness=1)

    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)
    entry.config(highlightthickness=1, highlightbackground="#555570")

    if show:
        entry.config(show=show)
    return entry


def criar_botao(parent, texto, comando, bg=THEME_BTN_BG):
    btn = tk.Button(parent, text=texto, font=FONT_DEFAULT, bg=bg, fg=THEME_FG,
                    width=22, height=2, command=comando, bd=0, relief="flat", cursor="hand2")
    btn.pack(pady=10)

    def on_enter(e):
        btn['bg'] = THEME_BTN_HOVER

    def on_leave(e):
        btn['bg'] = bg

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn



def tlprincipal(nome):
    janela2 = tk.Toplevel(janela)
    janela2.title("App de Cadastro")
    janela2.geometry("700x700")
    janela2.configure(bg=THEME_BG)

    tk.Label(janela2, text=f"Bem-vindo, {nome}!", font=FONT_TITLE,
             bg=THEME_BG, fg=THEME_FG).pack(pady=30)


    criar_botao(janela2, "Sair", janela2.destroy, bg="#004a02")


def listar_usuarios():
    janela_listar = tk.Toplevel(janela)
    janela_listar.title("Usuários Cadastrados")
    janela_listar.geometry("700x700")
    janela_listar.configure(bg=THEME_BG)

    tk.Label(janela_listar, text="Usuários Cadastrados", font=("Roboto", 16, "bold"),
             bg=THEME_BG, fg=THEME_FG).pack(pady=15)

    caixa_texto = tk.Text(janela_listar, width=80, height=20, font=("Consolas", 11),
                          bg=THEME_ENTRY_BG, fg=THEME_FG, bd=0)
    caixa_texto.pack(pady=10, padx=10)

    cursor.execute("SELECT id_usuario, nome, sobrenome, email, data_nascimento FROM usuario")
    usuarios = cursor.fetchall()

    if not usuarios:
        caixa_texto.insert(tk.END, "Nenhum usuário cadastrado ainda.")
        return

    for u in usuarios:
        caixa_texto.insert(tk.END, f"""
ID: {u[0]}
Nome: {u[1]} {u[2]}
Email: {u[3]}
----------------------------------------------
""")


def telacadastro():
    janela3 = tk.Toplevel(janela)
    janela3.title("Cadastro")
    janela3.geometry("700x700")
    janela3.configure(bg="#0f0103")

    tk.Label(janela3, text="Cadastro de Usuário", font=FONT_TITLE,
             bg="#0f0103", fg=THEME_FG).pack(pady=20)

    campos = {}
    frame_campos = tk.Frame(janela3, bg="#0f0103")
    frame_campos.pack(pady=10, padx=20, fill="x")

    campos["nome"] = criar_entry(frame_campos, "Nome:")
    campos["sobrenome"] = criar_entry(frame_campos, "Sobrenome:")
    campos["email"] = criar_entry(frame_campos, "Email:")
    campos["senha"] = criar_entry(frame_campos, "Senha:", show="*")


    def cadastrar():
        dados = (
            campos["nome"].get(),
            campos["sobrenome"].get(),
            campos["senha"].get(),
            campos["email"].get()

        )

        if "" in dados[1:]:
            messagebox.showerror("Erro", "Preencha todos os campos!")
            return

        try:
            cursor.execute("""
                INSERT INTO usuario (nome, sobrenome, senha, email)
                VALUES (?, ?, ?, ? )
            """, dados)
            conexao.commit()
            messagebox.showinfo("Sucesso", "Usuário cadastrado!")
            janela3.destroy()
        except sqlite3.IntegrityError:
            messagebox.showerror("Erro", "Email já está cadastrado!")

    criar_botao(janela3, "Cadastrar", cadastrar, bg="#c21dc4")


def login():
    email = entrada_email.get()
    senha = entrada_senha.get()

    cursor.execute("SELECT nome FROM usuario WHERE email=? AND senha=?", (email, senha))
    resultado = cursor.fetchone()

    if resultado:
        nome_usuario = resultado[0]
        messagebox.showinfo("Sucesso", "Login realizado!")
        tlprincipal(nome_usuario)
        janela.withdraw()
    else:
        messagebox.showerror("Erro", "Email ou senha incorretos!")


janela = tk.Tk()
janela.title("Login Do Usuário")
janela.geometry("700x700")
janela.configure(bg="#0f0103")


tk.Label(janela, text="Login Do Usuário", font=FONT_TITLE,
         bg="#0f0103", fg=THEME_FG).pack(pady=20)

frame_login = tk.Frame(janela, bg="#0f0103")
frame_login.pack(pady=10, padx=20, fill="x")

entrada_email = criar_entry(frame_login, "Email")
entrada_senha = criar_entry(frame_login, "Senha", show="*")

criar_botao(janela, "Entrar", login, bg="#c21dc4")
criar_botao(janela, "Cadastrar", telacadastro, bg="#c21dc4")

entrada_email.focus()

janela.mainloop()

