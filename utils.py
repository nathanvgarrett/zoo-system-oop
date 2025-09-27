import json
import os

def salvar_dados(dados, arquivo):
    try:
        with open(arquivo, 'w') as f:
            json.dump(dados, f, indent=4)
    except IOError as e:
        raise IOError(f"Erro ao salvar arquivo {arquivo}: {e}")

def carregar_dados(arquivo):
    try:
        if os.path.exists(arquivo):
            with open(arquivo, 'r') as f:
                return json.load(f)
        else:
            return None
    except IOError as e:
        raise IOError(f"Erro ao carregar arquivo {arquivo}: {e}")
    except json.JSONDecodeError as e:
        raise ValueError(f"Erro no formato JSON do arquivo {arquivo}: {e}")
    
def inicializar_dados_iniciais():
    # Dados iniciais se arquivos não existirem
    animais_data = [
        {"classe": "Leao", "nome": "Simba"},
        {"classe": "Macaco", "nome": "George"},
        {"classe": "Ave", "nome": "Tweety"}
    ]
    tratadores_data = [
        {"nome": "João"},
        {"nome": "Maria"}
    ]
    return animais_data, tratadores_data