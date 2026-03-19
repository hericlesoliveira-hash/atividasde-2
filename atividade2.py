# Parte I - Vetores

# 1. Soma de elementos
def soma_elementos(lista):
    soma = 0
    for num in lista:
        soma += num
    return soma

# 2. Contar números pares
def contar_pares(lista):
    contador = 0
    for num in lista:
        if num % 2 == 0:
            contador += 1
    return contador

# 3. Maior número
def maior_numero(lista):
    if not lista:
        return None
    maior = lista[0]
    for num in lista:
        if num > maior:
            maior = num
    return maior

# 4. Contar elementos maiores que um valor
def contar_maiores_que(lista, x):
    contador = 0
    for num in lista:
        if num > x:
            contador += 1
    return contador

# 5. Soma dos pares
def soma_pares(lista):
    soma = 0
    for num in lista:
        if num % 2 == 0:
            soma += num
    return soma

# 6. Verificar existência de elemento
def contem_elemento(lista, x):
    for num in lista:
        if num == x:
            return True
    return False

# 7. Inverter lista
def inverter_lista(lista):
    invertida = []
    for i in range(len(lista) - 1, -1, -1):
        invertida.append(lista[i])
    return invertida

# 8. Contar ocorrências
def contar_ocorrencias(lista, x):
    contador = 0
    for num in lista:
        if num == x:
            contador += 1
    return contador

# 9. Soma dos valores positivos
def soma_positivos(lista):
    soma = 0
    for num in lista:
        if num > 0:
            soma += num
    return soma

# 10. Produto dos elementos
def produto_elementos(lista):
    if not lista:
        return None
    produto = 1
    for num in lista:
        produto *= num
    return produto

# Parte II - Strings

# 11. Contar vogais
def contar_vogais(s):
    vogais = "aeiouAEIOU"
    contador = 0
    for caractere in s:
        if caractere in vogais:
            contador += 1
    return contador

# 12. Contar caracteres
def contar_caracteres(s):
    contador = 0
    for caractere in s:
        contador += 1
    return contador

# 13. Verificar palindrome
def eh_palindrome(s):
    s = s.lower()
    inverso = ""
    for i in range(len(s) - 1, -1, -1):
        inverso += s[i]
    return s == inverso

# 14. Contar ocorrências de um caractere
def contar_caractere(s, c):
    contador = 0
    for caractere in s:
        if caractere == c:
            contador += 1
    return contador

# 15. Substituir caractere
def substituir_caractere(s, c1, c2):
    resultado = ""
    for caractere in s:
        if caractere == c1:
            resultado += c2
        else:
            resultado += caractere
    return resultado

# 16. Maiúsculas e minúsculas
def contar_maiusculas_minusculas(s):
    maiusculas = 0
    minusculas = 0
    for caractere in s:
        if caractere.isupper():
            maiusculas += 1
        elif caractere.islower():
            minusculas += 1
    return f"Maiúsculas: {maiusculas} | Minúsculas: {minusculas}"

# 17. Remover espaços
def remover_espacos(s):
    resultado = ""
    for caractere in s:
        if caractere != " ":
            resultado += caractere
    return resultado

# 18. Primeiro caractere
def primeiro_caractere(s):
    if len(s) == 0:
        return None
    return s[0]

# --- Testes ---
print("=== Testes Vetores ===")
print("1. Soma elementos [1,2,3,4]:", soma_elementos([1, 2, 3, 4]))  # 10
print("2. Contar pares [1,2,3,4,5,6]:", contar_pares([1, 2, 3, 4, 5, 6]))  # 3
print("3. Maior número [3,7,2,9,5]:", maior_numero([3, 7, 2, 9, 5]))  # 9
print("4. Contar >5 [1,5,8,2,10], X=5:", contar_maiores_que([1, 5, 8, 2, 10], 5))  # 2
print("5. Soma pares [1,2,3,4,5,6]:", soma_pares([1, 2, 3, 4, 5, 6]))  # 12
print("6. Contém 7 [4,7,1,9]:", contem_elemento([4, 7, 1, 9], 7))  # True
print("7. Inverter [1,2,3,4]:", inverter_lista([1, 2, 3, 4]))  # [4, 3, 2, 1]
print("8. Contar 2 [1,2,2,3,2,4]:", contar_ocorrencias([1, 2, 2, 3, 2, 4], 2))  # 3
print("9. Soma positivos [-1,2,-3,4,5]:", soma_positivos([-1, 2, -3, 4, 5]))  # 11
print("10. Produto [1,2,3,4]:", produto_elementos([1, 2, 3, 4]))  # 24

print("\n=== Testes Strings ===")
print('11. Contar vogais "Programacao":', contar_vogais("Programacao"))  # 5
print('12. Contar caracteres "teste":', contar_caracteres("teste"))  # 5
print('13. Palindrome "arara":', eh_palindrome("arara"))  # True
print('13. Palindrome "casa":', eh_palindrome("casa"))  # False
print('14. Contar "a" em "banana":', contar_caractere("banana", "a"))  # 3
print('15. Substituir "a" por "o" em "banana":', substituir_caractere("banana", "a", "o"))  # "bonono"
print('16. Maiúsculas/minúsculas "AbCde":', contar_maiusculas_minusculas("AbCde"))  # Maiúsculas: 2 | Minúsculas: 3
print('17. Remover espaços "ola mundo":', remover_espacos("ola mundo"))  # "olamundo"
print('18. Primeiro caractere "python":', primeiro_caractere("python"))  # 'p'
print('18. String vazia:', primeiro_caractere(""))  # None
