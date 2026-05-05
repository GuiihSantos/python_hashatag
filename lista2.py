produtos = ['computador', 'celular', 'livros', 'tablet', 'monitor', 'teclado']
produto_ecommerce =[
    [1000,2500],
    [1500,3000],
    [1200,2000],
    [1300,2200],
    [1100,1800]
]

if 'livros' in produtos:
    i_livro = produtos.index('livros') #2
    produto_ecommerce[i_livro][1] = produto_ecommerce[i_livro][1] * 1.1
    print(produto_ecommerce[i_livro][1])