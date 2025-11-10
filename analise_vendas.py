import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = 'sales_data.csv'

data = pd.read_csv(file_path)

data_clean = data.dropna()

if 'Data' in data_clean.columns:
    data_clean['Data'] = pd.to_datetime(data_clean['Data'])

if 'Quantidade' in data_clean.columns and 'Preço Unitário' in data_clean.columns:
    data_clean['Total Venda'] = data_clean['Quantidade'] * data_clean['Preço Unitário']

category_sales = data_clean.groupby('Product Category')['Total Amount'].sum().sort_values()

plt.figure(figsize=(12, 7))

sns.barplot(x=category_sales.index, y=category_sales.values, palette="Blues", width=0.4)

for index, value in enumerate(category_sales.values):
    formatted_value = f'{value:,.2f}'  
    plt.text(index, value + 3000, formatted_value, ha='center', va='bottom', fontsize=14, fontweight='bold', color='#2C3E50')

plt.title('Vendas Totais por Categoria', fontsize=18, fontweight='bold', color='#2C3E50', pad=20)
plt.xlabel('Categoria de Produto', fontsize=16, fontweight='bold', color='#34495E')
plt.ylabel('Total de Vendas (R$)', fontsize=16, fontweight='bold', color='#34495E')

plt.xticks(rotation=0, fontsize=14, color='#34495E')

plt.yticks(fontsize=14, color='#34495E')

plt.gca().set_facecolor('#EAF2F8')

sns.despine(left=True, right=True, top=True, bottom=True)

plt.tight_layout()

plt.show()

import os
os.makedirs("output", exist_ok=True)
plt.savefig("output/vendas_por_categoria.png", dpi=300, bbox_inches="tight")








