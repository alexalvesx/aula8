import tkinter as tk

#tkinter vem com o Python: não instala nada

# o dominio NAO MUDA. a janela so importa o que ja existe
from dominio.livro import Livro
from dominio.usuario import Usuario
from dominio.emprestimo import Emprestimo

acervo = [
    Livro("Dom Casmurro", "Machado de Assis", 1899),
    Livro("Iracema", "Jose de Alencar", 1865),
    Livro("O cortico", "Aluisio Azevedo", 1890),
]
emprestimos = []  # Alterado para o plural para diferenciar da instância
usuario = Usuario("Aluno", "0000")

janela = tk.Tk()
janela.title("Biblioteca")
janela.geometry("460x360")   # largura x altura, em pixels

tk.Label(janela, text="Acervo", font=("Arial", 14)).pack(pady=6)

lista = tk.Listbox(janela, width=52, height=6)
for livro in acervo:
    lista.insert(tk.END, str(livro))    # str() chama o__str__ do SEU  livro
lista.pack(padx=10)

campo = tk.Entry(janela, width=32)  # Corrigido de widht para width
campo.pack(pady=8)

# criado agora, mas so aparece na tela la embaixo, depois dos botoes
resultado = tk.Label(janela, text="", fg="blue")

#esta funcao NINGUEM chama. quem chama e o clique
def emprestar():
    procurado = campo.get()   # le o que foi digitado

    # a mesma busca de segunda-feira
    escolhido = None
    for item in acervo:
        if item.titulo.lower() == procurado.lower():
            escolhido = item

    if escolhido is None:
        resultado.config(text="Nao esta no acervo. ", fg="red")
        return
    
    novo_emprestimo = Emprestimo(escolhido, usuario, "27/08/2026")
    emprestimos.append(novo_emprestimo)  # Adiciona à lista correta
    resultado.config(text="Emprestado: " + str(novo_emprestimo), fg="blue")

def devolver():
    if not emprestimos:
        resultado.config(text="Nao ha emprestimo.", fg="red")
        return

    emprestimo = emprestimos[-1]   # o ultimo emprestado
    try:
        emprestimo.devolver()
        resultado.config(text="Devolvido: " + str(emprestimo), fg="blue")
    except ValueError as erro:
        # a classe recusou. quem Mostra e a janela
        resultado.config(text=str(erro), fg="red")



# sem parenteses depois do nome: voce o NOME da funcao ao botao
tk.Button(janela, text="Emprestar", command=emprestar).pack()
tk.Button(janela, text="Devolver", command=devolver).pack(pady=4)

resultado.pack(pady=6)    # so agora o resultado aparece na tela

janela.mainloop()    # sempre a ULTIMY linha do arquivo