## 🛒 Produtos

Este projeto foi desenvolvido em Python com o objetivo de praticar manipulação de dados utilizando a biblioteca Pandas e estruturas nativas da linguagem, como listas, strings e tuplas. É um gerenciamento simples de inventário com Python e Pandas.

O programa realiza a leitura de um inventário a partir de um arquivo CSV, remove um produto específico, adiciona novos itens ao estoque e cria identificadores de produtos utilizando tuplas.

Este projeto faz parte dos meus estudos em desenvolvimento Python e tem como foco o aprendizado de manipulação de coleções e tratamento de dados.

---

## 🚀 Funcionalidades

- Leitura de um arquivo CSV utilizando Pandas.
- Conversão de uma coluna do DataFrame para uma lista.
- Remoção de um item específico do inventário.
- Inclusão de novos produtos utilizando o método extend().
- Conversão de uma string em lista com split().
- Criação de identificadores de produtos utilizando tuplas.
- Exibição do inventário atualizado no console.

---

## 🛠️ Tecnologias utilizadas

- Python 3
- Pandas
- PyCharm

---

## 📂 Estrutura do projeto
```text
inventario-python/
│
├── inventory.csv
├── produtos.py
└── README.md

```

---

## 📊 Fluxo do programa
```text
O programa executa as seguintes etapas:

1- Carrega os dados do arquivo inventory.csv.
2- Cria uma lista contendo os nomes dos produtos.
3- Exibe a lista original.
4- Remove o produto Cheesy Chompers.
5- Exibe a lista atualizada.
6- Recebe um novo carregamento de produtos.
7- Converte os novos produtos em uma lista utilizando split().
8- Adiciona os novos itens ao inventário utilizando extend().
9- Exibe o inventário atualizado.
10- Cria três identificadores de produtos utilizando tuplas.
```
---

## 📌 Conceitos de Python praticados

- Importação de bibliotecas
- Manipulação de arquivos CSV
- DataFrames com Pandas
- Listas
- Métodos remove()
- Métodos extend()
- Método split()
- Strings
- Tuplas
- Impressão de dados no console

---

## 📝 Código Principal
```text
import pandas as pd

#Carregamento do inventário e conversão para lista
inventory_df = pd.read_csv('inventory.csv')
inventory = inventory_df['product_name'].tolist()

#Remoção de item
inventory.remove('Cheesy Chompers')

#Adição de novos itens a partir de uma string
new_items_str = "Squeaky Sausages, Tuna Tidbits, Crunchy Carrots"
new_items = new_items_str.split(", ")
inventory.extend(new_items)

#Criação de IDs de produtos com tuplas
product_id1 = ("Salmon Snacks", "Small")
product_id2 = ("Cheesy Chompers", "Medium")
product_id3 = ("Peanut Butter Biscuits", "Large")
```
---

## 📈 Exemplo de saída
```text
Lista original:
['Salmon Snacks', 'Cheesy Chompers', 'Peanut Butter Biscuits']

Remoção do elemento Cheesy Chompers:
['Salmon Snacks', 'Peanut Butter Biscuits']

Chegou um novo carregamento de iguarias gourmet!

['Squeaky Sausages', 'Tuna Tidbits', 'Crunchy Carrots']

Lista atualizada:
['Salmon Snacks',
 'Peanut Butter Biscuits',
 'Squeaky Sausages',
 'Tuna Tidbits',
 'Crunchy Carrots']

Product IDs:
('Salmon Snacks', 'Small')
('Cheesy Chompers', 'Medium')
('Peanut Butter Biscuits', 'Large')
```

---

## 💡 Possíveis melhorias

Como evolução deste projeto, algumas funcionalidades podem ser adicionadas:

- Inserção de produtos pelo usuário.
- Exclusão de produtos por código.
- Atualização automática do arquivo CSV.
- Busca de produtos por nome.
- Controle de quantidade em estoque.
- Interface gráfica ou interface web.
- Tratamento de exceções para produtos inexistentes.
- Organização do código em funções.

---

👤 Autor: Desenvolvido por Alexandre Dias Garcia

Aspirante em Desenvolvimento Python

🧑‍💻 Alexandre Dias Garcia 🔗 https://www.linkedin.com/in/alexandred-garcia

📧 alexandredgarcia23@gmail.com
