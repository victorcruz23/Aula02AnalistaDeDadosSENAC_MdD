import pandas as pd
import os

os.system ("cls")

df_plan_custos = pd.read_csv("planilha_de_custos.csv")
print (df_plan_custos.head())

print ("\n Dados Obtidos")
print (45 * "=")
print (df_plan_custos.head())

df_plan_custos["Custo Total (R$)"] = (
    df_plan_custos["Preco de Compra (R$)"] + 
    (df_plan_custos["Preco de Compra (R$)"] * df_plan_custos["Imposto (%)"] / 100) +
    df_plan_custos ["Frete (R$)"] +
    df_plan_custos ["Taxa Operacional (R$)"]
    )

print (df_plan_custos.head())