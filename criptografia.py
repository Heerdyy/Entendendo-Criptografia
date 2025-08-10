from cryptography.fernet import Fernet

# criando o filekey e a key
# with open('filekey', 'wb') as arquivo:
#     chave = Fernet.generate_key()
#     arquivo.write(chave)

# objeto da chave
with open('filekey', 'rb') as arquivo:
    chave = arquivo.read()
    objeto_chave = Fernet(chave)

# criptografando
# with open('arquivo.txt', 'rb') as arquivo_texto:
#     conteudo_texto = arquivo_texto.read()
#     criptografado = objeto_chave.encrypt(conteudo_texto)

# Passando o conteudo criptografado para o arquivo.txt
# with open('arquivo.txt', 'wb') as arquivo:
#     arquivo.write(criptografado)

# Descriptografando 
with open('arquivo.txt', 'rb') as arquivo:
    arquivo_criptografado = arquivo.read()
    conteudo_descriptografado = objeto_chave.decrypt(arquivo_criptografado)

with open('arquivo.txt', 'wb') as arquivo:
    arquivo.write(conteudo_descriptografado)

# OBS's:
# 1. A chave só pode ser rodada uma vez no código, pois se for executado novamente não será a mesma chave que foi usada para criptografar os conteúdos
# 2. Quando for descriptografar é importando deixar em comentário ou tirar do código a parte do código que criptografa a mensagem, após de já ter passado o conteúdo criptografado para o arquivo.txt
# 3. É importante que o conteúdo do arquivo torne-se binário, segue como fazer:
# - Através do with open(arquivo, 'rb/wb'): onde o arquivo será lido/escrito em binário
# - Métodos encode()/ decode(): objeto_chave.encrypt(arquivo.encode()) // objeto_chave.decrypt(arquivo.decode())
