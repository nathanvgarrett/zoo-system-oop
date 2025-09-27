# Gerenciamento de Zoológico

Este é um projeto final para a disciplina de Programação Orientada a Objetos (POO) em Python. O objetivo é desenvolver uma aplicação que permita o controle e gerenciamento de animais em um zoológico, abrangendo conceitos como funções, listas, filas, dicionários, manipulação de arquivos, classes, interfaces, herança, polimorfismo, encapsulamento, construtores e tratamento de exceções.

## Motivação e Objetivo

O projeto visa criar uma aplicação Python para gerenciar tarefas relacionadas ao cuidado de animais em um zoológico. Os tratadores realizam atividades como tratar, alimentar, limpar recintos e proporcionar banho de sol aos animais. O administrador pode rastrear essas atividades, incluindo quantos animais foram tratados e quais tratadores executaram as tarefas.

## Contextualização

No contexto de um zoológico, os animais precisam de cuidados específicos em horários programados. Os tratadores lidam com essas tarefas diariamente, enquanto o administrador precisa de relatórios precisos sobre as atividades realizadas.

## Funcionalidades

### Tarefas do Tratador:
- **Tratar Animais**: Fornecer cuidados específicos a cada espécie.
- **Alimentar Animais**: Alimentar em horários específicos com alimentos apropriados.
- **Limpar Recintos**: Limpar os recintos em horários programados.
- **Banho de Sol**: Permitir que animais tomem banho de sol diariamente.

### Tarefas do Administrador:
- **Rastrear Atividades**: Visualizar logs de atividades, incluindo contagem de animais tratados e responsáveis pelas tarefas.

O sistema utiliza herança (classes derivadas de `Animal` e `Tratador`), polimorfismo (métodos sobrescritos como `alimentar` e `tratar`), encapsulamento (atributos privados), filas para cronogramas de tarefas, listas e dicionários para gerenciamento de dados, manipulação de arquivos JSON para persistência e tratamento de exceções.

## Requisitos

- Python 3.6 ou superior.
- Bibliotecas padrão: `abc`, `collections`, `datetime`, `json`, `os`, `sys`.
- Nenhuma biblioteca externa é necessária.

## Instalação

1. Clone o repositório:
   ```
   git clone https://github.com/nathanvgarrett/zoo-system-oop
   ```
2. Navegue para o diretório do projeto:
   ```
   cd zoo-system-oop
   ```
3. (Opcional) Crie um ambiente virtual:
   ```
   python -m venv venv
   source venv/bin/activate  # No Windows: venv\Scripts\activate
   ```

## Uso

Execute o programa principal:
```
python main.py
```

### Menu Principal:
- **1. Modo Tratador**: Selecione um tratador e execute tarefas como tratar, alimentar, limpar ou banho de sol. Adicione tarefas à fila ou execute a próxima.
- **2. Modo Administrador**: Visualize logs de atividades e contagem de animais tratados.
- **3. Salvar e Sair**: Salva dados em arquivos JSON (`animais.json`, `tratadores.json`) e logs em `logs.txt`.

Exemplo de interação:
- No modo Tratador, selecione um animal e execute uma tarefa. As ações são registradas automaticamente.
- No modo Administrador, veja o rastreamento com timestamps.

Dados iniciais incluem animais como Simba (Leão), George (Macaco) e Tweety (Ave), e tratadores como João e Maria. Os dados são carregados/salvados em arquivos para persistência.

## Estrutura do Projeto

O projeto é modularizado em arquivos separados para facilitar a manutenção:

- **`animal.py`**: Classes abstrata `Animal` e derivadas (`Leao`, `Macaco`, `Ave`) com métodos polimórficos.
- **`tratador.py`**: Classe `Tratador` com fila de tarefas (usando `deque`) e métodos para executar ações.
- **`recinto.py`**: Classe `Recinto` para gerenciamento de limpeza.
- **`administrador.py`**: Classe `Administrador` para logs e rastreamento.
- **`utils.py`**: Funções para manipulação de arquivos JSON e inicialização de dados.
- **`main.py`**: Programa principal com menus interativos e tratamento de exceções.

## Tarefas Implementadas

Conforme a especificação:
1. **Definir Classes e Estruturas**: Classes base e derivadas definidas.
2. **Implementar Classes**: Classes para animais, tratadores e recintos implementadas.
3. **Gerenciar Alimentação**: Lógica polimórfica para alimentação.
4. **Gerenciar Tratamento**: Lógica polimórfica para tratamento.
5. **Gestão dos Arquivos**: Leitura e escrita em JSON.
7. **Rastreamento de Atividades pelo Administrador**: Logs com timestamps e contagem de animais tratados.
8. **Implementar Menus**: Menus interativos no console.

## Considerações Finais

- O código é documentado com comentários.
- Tratamento de exceções é incluído para erros como tarefas inexistentes ou arquivos inválidos.
- Para expansão, adicione mais classes de animais ou funcionalidades como agendamento automático.