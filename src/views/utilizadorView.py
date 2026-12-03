import tkinter as tk
from tkinter import messagebox
from src.controllers.utilizadorController import UtilizadorController


class UtilizadorView:

    def __init__(self, root, callback_sucesso_login=None):
        self.root = root    # janela principal vinda do main.py
        self.controller = UtilizadorController()
        self.utilizador_id = None  # ID do utilizador autenticado
        self.callback_sucesso_login = callback_sucesso_login
        
        self.root.title("SpaceHub — Gestão de Espaço")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        self.utilizador_var = tk.StringVar()
        self.password_var = tk.StringVar()
        
        self.exibir_menu()  # Exibe o menu de login ao iniciar a aplicação

    def exibir_menu(self):
        # LabelFrame de acesso
        frame = tk.LabelFrame(self.root, text="Acesso ao Sistema", padx=20, pady=20)
        frame.pack(padx=40, pady=60, fill="both")

        tk.Label(frame, text="Utilizador:").grid(row=0, column=0, sticky="e", padx=5)
        
        # Guarda a referência do Entry corretamente separada do .grid()
        self.txtNome = tk.Entry(frame, textvariable=self.utilizador_var, width=25)
        self.txtNome.grid(row=0, column=1, pady=5, padx=5)

        tk.Label(frame, text="Password:").grid(row=1, column=0, sticky="e", padx=5)
        
        # Guarda a referência do Entry da password corretamente
        self.txtPass = tk.Entry(frame, textvariable=self.password_var, show="*", width=25)
        self.txtPass.grid(row=1, column=1, pady=5, padx=5)

        tk.Button(frame, text="Entrar", width=12, command=self.entrar).grid(
            row=2, column=0, columnspan=1, pady=(15, 5))

        # Botão de registo
        tk.Button(frame, text="Criar Conta", width=12, command=self.abrir_registo).grid(
            row=2, column=1, columnspan=1, pady=(15, 5))

    def menu_principal(self): # menu_principal(): arranca o mainloop
        self.exibir_menu()
        self.root.mainloop()

    def entrar(self):       # Autenticar Utilizador
        login = self.utilizador_var.get().strip()
        passhash = self.password_var.get().strip()

        if not login or not passhash:   # Campos vazios
            messagebox.showerror("Erro", "Preencha o utilizador e a password.")
            return

        if self.controller.autenticar_utilizador(login, passhash):
            self.utilizador_id = self.controller.get_utilizador_id(login)
            self.membro_id = self.controller.get_utilizador_info(self.utilizador_id).membro_id
            # Limpa os campos de texto
            self.utilizador_var.set("")
            self.password_var.set("")
            
            # Oculta a janela de login PRIMEIRO
            self.root.withdraw()
            
            # Dispara a função do main.py para abrir o menu de membro
            if self.callback_sucesso_login:
                self.callback_sucesso_login(self.utilizador_id, self.membro_id)
        else:   # Falha de autenticação
            messagebox.showerror("Erro", f"Falha ao autenticar o utilizador '{login}'.")

    def abrir_registo(self):    # Criar Utilizador
        login = self.utilizador_var.get().strip()
        passhash = self.password_var.get().strip()

        if not login or not passhash:
            messagebox.showerror("Erro", "Preencha todos os campos.", parent=self.root)
            return

        if self.controller.registar_utilizador(login, passhash):
            messagebox.showinfo(
                "Sucesso", f"Utilizador '{login}' registado com sucesso!", parent=self.root)
        else:
            messagebox.showerror(
                "Erro", f"Falha ao registar o utilizador '{login}'.", parent=self.root)

        # Limpar campos após tentativa de registo
        self.utilizador_var.set("")
        self.password_var.set("")