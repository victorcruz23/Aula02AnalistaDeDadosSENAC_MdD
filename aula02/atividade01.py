# Itens esperados no relatório:
# •	Visão geral dos dados da planilha; 
# •	Quantidade total de peças vendidas; 
# •	Média dos preços dos produtos; 
# •	Produto com maior faturamento; 
# •	Produto com menor faturamento; 
# •	Produtos com nível de satisfação baixo.
# •	Produtos com faturamento acima da média.

import pandas as pd 

df_roupas = pd.read_excel("vendas_roupas.xlsx")
print (df_roupas)

print ("\n Quantidade total de peças")
print(45 * '=')
print (df_roupas["Unidades Vendidas"].sum())

print ("\n Media dos preços")
print(45 * '=')
print (df_roupas["Preço por Unidade (R$)"].mean())

print ("\n Produto com maior faturamento")
print (45 * "=")
print (df_roupas.loc[df_roupas["Faturamento Total (R$)"].idxmax(),"Produto"])
print (df_roupas["Faturamento Total (R$)"].max())

print ("\n Produto com menor faturamento")
print (45 * "=")
print (df_roupas.loc[df_roupas["Faturamento Total (R$)"].idxmin(),"Produto"])
print (df_roupas["Faturamento Total (R$)"].min())

print ("\n Produtos acima da media")
print (f'Media = {df_roupas["Faturamento Total (R$)"].mean()}')
print (45 * "=")
media = df_roupas ["Faturamento Total (R$)"].mean()
print (df_roupas[df_roupas["Faturamento Total (R$)"]>=media])

print ("\n Produtos com Satisfação Baixa")
print (df_roupas[df_roupas["Satisfação"]=="Baixo"])