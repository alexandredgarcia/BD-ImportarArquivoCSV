# Importe uma ferramenta poderosa chamada "pandas", que você usará para trabalhar com dados e organizá-los facilmente.
import pandas as pd

# Carregue o inventário a partir do arquivo CSV.
inventory_df = pd.read_csv('/Users/alexa/Desktop/CURSO PYTHON/CURSO COURSERA MICROSOFT/TESTE/inventory.csv')


# Extraia os nomes dos produtos do DataFrame e armazene-os em uma lista.
inventory = inventory_df['product_name'].tolist()
print('Lista original:')
print(inventory)

#Remover o elemento "Cheesy Chompers"
print('\nRemoção do elemento Cheesy Chompers:')
inventory.remove('Cheesy Chompers')

# Imprima a lista de inventário e inspecione o resultado.
print(inventory)

print("\nChegou um novo carregamento de iguarias gourmet!")

# Novo carregamento de produtos! (fornecido como uma string)
new_items_str = "Squeaky Sausages, Tuna Tidbits, Crunchy Carrots"

# Converta a string em uma lista e armazene os itens na variável `new_items`.
new_items = new_items_str.split(", ")
print(new_items)

# Atualize a lista de inventário adicionando "new_items" ao método extend()
inventory.extend(new_items)

print("\nLista atualizada com os elementos acima incluídos:")
print(inventory)

# Crie alguns IDs de produto como tuplas.
product_id1 = ("Salmon Snacks", "Small")
product_id2 = ("Cheesy Chompers", "Medium")
product_id3 = ("Peanut Butter Biscuits", "Large")

# Imprima os IDs dos produtos
print("\nProduct IDs:")
print(product_id1)
print(product_id2)
print(product_id3)
