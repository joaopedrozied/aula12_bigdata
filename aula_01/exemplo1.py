import pandas as pd

produtos = ['Notebook', 'Smartphone','Tablet', 'Smartwatch', 'Câmera', 'Notebook']
qtds_estoque = [16, 28, 19, 13, 26, 9]

serie_produtos = pd.Series(produtos)
serie_quantidade = pd.Series(qtds_estoque)
print(serie_quantidade)
# print(produtos)

# Printando pelo rótulo
# print(serie_produtos[1])
# Printando pelo rótulo
# print(serie_produtos[[2, 5]])
# Printando pelo 2 rótulo
# print(serie_produtos[[2, 5]].values)

# Filtrando elementos
# print(serie_quantidade[serie_quantidade < 20]) # mostra os menores que 20
# print(serie_produtos[serie_produtos == 'Notebook']) # mostrar somente os notebooks
print(serie_produtos[serie_produtos.str.startswith('Smart')]) # filtra pelo início Smart
print(serie_produtos[serie_produtos.str.endswith('phone')]) # filtra pelo final phone
print(serie_produtos[serie_produtos.str.contains('phone')]) # filtra se contiver a palavra phone

# Operações:
serie_quantidade = serie_quantidade + 10
print(serie_quantidade)
serie_quantidade[serie_quantidade > 30] += 25
print(serie_quantidade)

# Multiplicação entre series
preco = [3000, 800, 2500, 600, 1990, 850]
total = serie_quantidade * preco
print(total)