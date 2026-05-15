# pip install openpyxl - é necessário instalar a extensao para que possa ler os arquivos excel (.xls/xlsx)

import pandas as pd 

df_eletricos = pd.read_excel("vendas_eletronicos.xlsx")
# print (df_eletricos)

print('\n Maior Valor de Faturamento')
print(45 * '=')
print (df_eletricos.loc[df_eletricos["Faturamento Total (R$)"].idxmax(),"Produto"])
print (df_eletricos["Faturamento Total (R$)"].max())

print('\n Menor Valor de Faturamento')
print(45 * '=')
print (df_eletricos.loc[df_eletricos["Faturamento Total (R$)"].idxmin(),"Produto"])
print (df_eletricos["Faturamento Total (R$)"].min())

print('\n Preço Medio')
print(45 * '=')
print (df_eletricos["Preço por Unidade (R$)"].mean())

print('\n Total vendido')
print(45 * '=')
print (df_eletricos["Unidades Vendidas"].sum())

print('\n Produtos Acima da Media')
print(45 * '=')
media = df_eletricos ["Faturamento Total (R$)"].mean()
print(df_eletricos[df_eletricos['Faturamento Total (R$)']>=media])


