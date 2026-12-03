import tkinter as tk
from db.connection import data_base_config
from src.views.membroView import MembroView
from src.views.utilizadorView import UtilizadorView


def abrir_menu_membro(root, utilizador_id, membro_id):
    # Cria uma janela Toplevel para o menu de membro,
    # passando o root.deiconify para restaurar o login ao terminar sessão
    janela_membro = tk.Toplevel(root)
    MembroView(janela_membro, utilizador_id, membro_id, callback_voltar=root.deiconify)


def main():
    # Configuração da base de dados (True se quiser resetar a BD)
    data_base_config(False)

    # Cria a janela principal (root) do Tkinter para a aplicação
    root = tk.Tk()

    # Inicializa a vista de utilizador (janela de autenticação/login)
    # Usamos uma função lambda para passar o root em conjunto com o ID recebido
    app = UtilizadorView(root, callback_sucesso_login=lambda uid, mid: abrir_menu_membro(root, uid, mid))

    # Inicia o loop principal da interface gráfica
    root.mainloop()


if __name__ == "__main__":
    main()