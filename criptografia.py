# Código passado pelo professor para poder usar a biblioteca

# Instalar --> pip install cryptography
# Para criptografar dvemos tranfomar string em bytes
#encode() -> converter string para byte
#decode() -> converter byte para string

from cryptography.fernet import Fernet

# Usamos uma chave que servirira para criptografar e descriptografar o 
# conteúdo, caso oerca essa chave não será possível voltar o conteúdo
# ao valor original!
CHAVE = Fernet.generate_key() # Gera uma chave aleatória
print (f"Chave Gerada: {CHAVE}")

# Criamos uma variavel para associar a chave de criptografia e
# usar os metodos encrypt() para criptografar ou
# decrypt() para descriptografar
criptografia = Fernet(CHAVE)

nome = "matheus"

print(f"Nome sem criptografia: {nome}")


#CRIPTOGRAFANDO
nome_criptografado = criptografia.encrypt(nome.encode()).decode() # Criptografa o nome e converte para string
print(f"Nome criptografado: {nome_criptografado}")

#DESCRIPTOGRAFANDO
nome_descriptografado = criptografia.decrypt(nome_criptografado.encode()).decode() # Descriptografa o nome e converte para string
print(f"Nome descriptografado: {nome_descriptografado}")
