import dbsqlite as SQLite
import os,time
from cryptography.fernet import Fernet

os.system("cls")
SQLite.config(r"E:\MatheusMondini\BackEnd\ativs\criptografia\banco.db")

def criar_tabela():
    sql = """
    CREATE TABLE IF NOT EXISTS USUARIOS (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        NOME VARCHAR(255),
        NºCONTA_CORRENTE VARCHAR(255),
        CPF VARCHAR(255),
        NºCELULAR VARCHAR(255),
        CHAVE VARCHAR(255)
    );
    """
    SQLite.execute_non_query(sql)
    print("Tabela criada com sucesso!")

def menu():
    os.system("cls")
    print("-- Menu de Opções --")
    print("1- Cadastrar Conta Corrente")
    print("2- Exibir Contas Cadastradas")
    print("3- Sair")

def cadastrar_conta():
    CHAVE = Fernet.generate_key().decode()
    criptografia = Fernet(CHAVE)
    print(f"Chave Gerada: {CHAVE}")
    nome = input("Digite o nome do usuário:").title()
    numero_conta = input("Digite o número da conta corrente:")
    cpf = input("Digite o CPF do usuário:")
    celular = input("Digite o número de celular do usuário:")
    nconta_criptografado = criptografia.encrypt(numero_conta.encode()).decode()
    cpf_criptografado = criptografia.encrypt(cpf.encode()).decode()
    sql = ""
    sql = f"""INSERT INTO USUARIOS (NOME, NºCONTA_CORRENTE, CPF, NºCELULAR, CHAVE)
      VALUES ('{nome}', '{nconta_criptografado}', '{cpf_criptografado}', '{celular}', '{CHAVE}');"""
    SQLite.execute_non_query(sql)
    print("Cliente Cadastrado!")
    enter = input("Pressione ENTER para continuar...")

def exibir_contas():
    sql = "SELECT * FROM USUARIOS"
    contas = SQLite.execute_query(sql)
    if not contas:
        print("Nenhuma conta cadastrada!")
    else:
        for i in contas:
            CHAVE = i['CHAVE'].encode()
            criptografia = Fernet(CHAVE)
            print(f"""
ID: {i['id']}|
Nome: {i['NOME']}
Nº Conta Corrente: {criptografia.decrypt(i['NºCONTA_CORRENTE'].encode()).decode()}
CPF: {criptografia.decrypt(i['CPF'].encode()).decode()}
Nº Celular: {i['NºCELULAR']}""")
    enter = input("Pressione ENTER para continuar...")
