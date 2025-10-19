### Exercício 1: Verificação de Qualidade de Dados
# Você está analisando um conjunto de dados de vendas e precisa garantir 
# que todos os registros tenham valores positivos para `quantidade` e `preço`. 
# Escreva um programa que verifique esses campos e imprima "Dados válidos" se ambos 
# forem positivos ou "Dados inválidos" caso contrário.
valor_quantidade = float(input("Digite a quantidade vendida: "))
valor_preco = float(input("Digite o preço do produto: "))   
if valor_quantidade > 0 and valor_preco > 0:
    print("Dados válidos")  
else:
    print("Dados inválidos")    





### Exercício 2: Classificação de Dados de Sensor
# Imagine que você está trabalhando com dados de sensores IoT. 
# Os dados incluem medições de temperatura. Você precisa classificar cada leitura 
# como 'Baixa', 'Normal' ou 'Alta'. Considerando que:   
# - 'Baixa' é qualquer valor abaixo de 15°C  
# - 'Normal' é qualquer valor entre 15°C e 25°C (inclusive)     
# - 'Alta' é qualquer valor acima de 25°C  
# Escreva um programa que leia uma temperatura e imprima sua classificação.

temperatura = float(input("Digite a temperatura em °C: "))
if temperatura < 15:    
    print("Baixa")
elif 15 <= temperatura <= 25:
    print("Normal")
else:
    print("Alta")   

### Exercício 3: Filtragem de Logs por Severidade
# Você está analisando logs de uma aplicação e precisa filtrar mensagens 
# com severidade 'ERROR'. Dado um registro de log em formato de dicionário 
# como `log = {'timestamp': '2021-06-23 10:00:00', 'level': 'ERROR', 'message': 'Falha na conexão'}`, 
# escreva um programa que imprima a mensagem se a severidade for 'ERROR'.
# Exercício 3: Filtragem de Logs por Severidade

# Dicionário representando um registro de log
log = {
    'timestamp': '2021-06-23 10:00:00',
    'level': 'ERROR',
    'message': 'Falha na conexão'
}

# Verifica se o nível de severidade é "ERROR"
if log['level'] == 'ERROR':
    # Exibe apenas a mensagem do log
    print(log['message'])

    


### Exercício 4: Validação de Dados de Entrada
# Antes de processar os dados de usuários em um sistema de recomendação, 
# você precisa garantir que cada usuário tenha idade entre 18 e 65 anos e tenha 
# fornecido um email válido. Escreva um programa que valide essas condições 
# e imprima "Dados de usuário válidos" ou o erro específico encontrado.
idade = int(input("Digite a idade do usuário: "))
email = input("Digite o email do usuário: ")
if 18 <= idade <= 65:
    if "@" in email and "." in email:
        print("Dados de usuário válidos")
    else:
        print("Email inválido")
else:
    print("Idade inválida") 

### 4.1 Versão aprimorada com múltiplos erros
# import re

idade_txt = input("Digite a idade do usuário: ").strip()
email = input("Digite o email do usuário: ").strip()

erros = []

# idade
try:
    idade = int(idade_txt)
    if not (18 <= idade <= 65):
        erros.append("Idade fora do intervalo permitido (18 a 65).")
except ValueError:
    erros.append("Idade deve ser um número inteiro.")

# email (checagem simples)
if not re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", email):
    erros.append("Email inválido.")

if erros:
    print("\n".join(erros))
else:
    print("Dados de usuário válidos")
    


### Exercício 5: Detecção de Anomalias em Dados de Transações
# Você está trabalhando em um sistema de detecção de fraude e precisa identificar 
# transações suspeitas. Uma transação é considerada suspeita se o valor for superior 
# a R$ 10.000 ou se ocorrer fora do horário comercial (antes das 9h ou depois das 18h). 
# Dada uma transação como `transacao = {'valor': 12000, 'hora': 20}`, verifique se ela é suspeita.
transacao = {'valor': 12000, 'hora': 20}
if transacao['valor'] > 10000 or transacao['hora'] < 9 or transacao['hora'] > 18:
    print("Transação suspeita") 


### Exercício 6. Contagem de Palavras em Textos
# Objetivo:** Dado um texto, contar quantas vezes cada palavra única aparece nele.
texto = input("Digite um texto: ")
palavras = texto.split()    
contagem_palavras = {}
for palavra in palavras:
    palavra = palavra.lower()
    if palavra in contagem_palavras:
        contagem_palavras[palavra] += 1
    else:
        contagem_palavras[palavra] = 1      
print("Contagem de palavras:", contagem_palavras)

### Exercício 7. Normalização de Dados
# Objetivo:** Normalizar uma lista de números para que fiquem na escala de 0 a 1.
numeros = [10, 20, 30, 40, 50]
min_num = min(numeros)  
max_num = max(numeros)
numeros_normalizados = [(num - min_num) / (max_num - min_num) for num in numeros]
print("Números normalizados:", numeros_normalizados)


### Exercício 8. Filtragem de Dados Faltantes
# Objetivo:** Dada uma lista de dicionários representando dados de usuários, filtrar aqueles que têm um campo específico faltando
usuarios = [
    {'nome': 'Alice', 'idade': 30},
    {'nome': 'Bob'},
    {'nome': 'Charlie', 'idade': 25}    
]
usuarios_com_idade = [usuario for usuario in usuarios if 'idade' in usuario]    
print("Usuários com idade:", usuarios_com_idade)


# Exercício 8.1 Filtragem de Dados Faltantes
# Objetivo: Dada uma lista de dicionários representando dados de usuários,
# filtrar aqueles que têm um campo específico faltando.

usuarios = [
    {'nome': 'Alice', 'idade': 30},
    {'nome': 'Bob'},
    {'nome': 'Charlie', 'idade': 25}    
]

usuarios_com_idade = [usuario for usuario in usuarios if 'idade' in usuario]
usuarios_sem_idade = [usuario for usuario in usuarios if 'idade' not in usuario]

print("Usuários com idade:", usuarios_com_idade)
print("Usuários sem idade:", usuarios_sem_idade)


### Exercício 9. Extração de Subconjuntos de Dados
# Objetivo:** Dada uma lista de números, extrair apenas aqueles que são pares.
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numeros_pares = [num for num in numeros if num % 2 == 0]
print("Números pares:", numeros_pares)


### Exercício 10. Agregação de Dados por Categoria
# Objetivo:** Dado um conjunto de registros de vendas, calcular o total de vendas por categoria.
vendas = [
    {'categoria': 'Eletrônicos', 'valor': 1500},
    {'categoria': 'Roupas', 'valor': 500},
    {'categoria': 'Eletrônicos', 'valor': 2000},
    {'categoria': 'Alimentos', 'valor': 300},
    {'categoria': 'Roupas', 'valor': 700}    
]

total_vendas_por_categoria = {}
for venda in vendas:
    categoria = venda['categoria']
    valor = venda['valor']
    if categoria in total_vendas_por_categoria:
        total_vendas_por_categoria[categoria] += valor
    else:
        total_vendas_por_categoria[categoria] = valor
print("Total de vendas por categoria:", total_vendas_por_categoria)

### Exercícios com WHILE

### Exercício 11. Leitura de Dados até Flag
# Ler dados de entrada até que uma palavra-chave específica ("sair") seja fornecida.
while True:
    entrada = input("Digite um dado (ou 'sair' para encerrar): ")
    if entrada.lower() == 'sair':
        break
    print("Dado recebido:", entrada)



### Exercício 12. Validação de Entrada
# Solicitar ao usuário um número dentro de um intervalo específico até que a entrada seja válida.
while True:
    numero = float(input("Digite um número entre 1 e 10: "))
    if 1 <= numero <= 10:
        print("Número válido:", numero)
        break
    else:
        print("Número inválido. Tente novamente.")  


### Exercício 13. Consumo de API Simulado
# Simular o consumo de uma API paginada, onde cada "página" de dados é processada em loop até que não haja mais páginas.
pagina = 1
while True:
    print(f"Processando página {pagina}...")
    # Simulação de condição de término (por exemplo, após 5 páginas)
    if pagina >= 5:
        print("Todas as páginas processadas.")
        break
    pagina += 1



### Exercício 14. Tentativas de Conexão
# Simular tentativas de reconexão a um serviço com um limite máximo de tentativas.
tentativas = 0
max_tentativas = 5  
while tentativas < max_tentativas:
    tentativas += 1
    print(f"Tentativa {tentativas} de conexão...")
    # Simulação de falha de conexão
    if tentativas == max_tentativas:
        print("Conexão falhou após várias tentativas.")
        break
    else:
        print("Conexão bem-sucedida!")
        break


### Exercício 15. Processamento de Dados com Condição de Parada
# Processar itens de uma lista até encontrar um valor específico que indica a parada.
itens = [10, 20, 30, -1, 40, 50]
index = 0   
while index < len(itens):
    item = itens[index]
    if item == -1:
        print("Valor de parada encontrado. Encerrando processamento.")
        break
    print("Processando item:", item)
    index += 1
