import sys
from animal import Leao, Macaco, Ave
from tratador import Tratador
from recinto import Recinto
from administrador import Administrador
from utils import salvar_dados, carregar_dados, inicializar_dados_iniciais

def criar_animal(dado):
    if dado["classe"] == "Leao":
        return Leao(dado["nome"])
    elif dado["classe"] == "Macaco":
        return Macaco(dado["nome"])
    elif dado["classe"] == "Ave":
        return Ave(dado["nome"])
    else:
        raise ValueError(f"Classe de animal desconhecida: {dado['classe']}")

def main():
    admin = Administrador()
    animais = []
    tratadores = []
    recintos = []

    # Carregar ou inicializar dados -
    try:
        animais_data = carregar_dados("animais.json") or inicializar_dados_iniciais()[0]
        tratadores_data = carregar_dados("tratadores.json") or inicializar_dados_iniciais()[1]

        for dado in animais_data:
            animal = criar_animal(dado)
            animais.append(animal)
            recintos.append(Recinto(len(recintos) + 1, animal))

        for dado in tratadores_data:
            tratadores.append(Tratador(dado["nome"]))

    except (IOError, ValueError) as e:
        print(f"Erro ao inicializar dados: {e}")
        sys.exit(1)

    while True:
        print("\nMenu Principal:")
        print("1. Modo Tratador")
        print("2. Modo Administrador")
        print("3. Salvar e Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            # Selecionar tratador
            print("\nTratadores disponíveis:")
            for i, t in enumerate(tratadores):
                print(f"{i+1}. {t.nome}")
            idx = int(input("Selecione o tratador: ")) - 1
            if 0 <= idx < len(tratadores):
                tratador = tratadores[idx]
                while True:
                    print("\nMenu Tratador:")
                    print("1. Tratar Animal")
                    print("2. Alimentar Animal")
                    print("3. Limpar Recinto")
                    print("4. Banho de Sol")
                    print("5. Adicionar Tarefa à Fila")
                    print("6. Executar Próxima Tarefa")
                    print("7. Voltar")
                    sub_op = input("Escolha uma opção: ")

                    if sub_op == "7":
                        break

                    # Listar animais
                    print("\nAnimais disponíveis:")
                    for i, a in enumerate(animais):
                        print(f"{i+1}. {a.nome} ({a.especie})")
                    animal_idx = int(input("Selecione o animal: ")) - 1
                    if 0 <= animal_idx < len(animais):
                        animal = animais[animal_idx]
                        recinto = recintos[animal_idx]  # Assumindo um recinto por animal

                        try:
                            if sub_op == "1":
                                print(tratador.tratar_animal(animal, admin))
                            elif sub_op == "2":
                                print(tratador.alimentar_animal(animal, admin))
                            elif sub_op == "3":
                                print(tratador.limpar_recinto(recinto, admin))
                            elif sub_op == "4":
                                print(tratador.banho_sol_animal(animal, admin))
                            elif sub_op == "5":
                                # Adicionar tarefa exemplo (lambda para polimorfismo)
                                tarefa = lambda: tratador.alimentar_animal(animal, admin)
                                tratador.adicionar_tarefa(tarefa)
                                print("Tarefa adicionada à fila.")
                            elif sub_op == "6":
                                print(tratador.executar_proxima_tarefa())
                        except ValueError as e:
                            print(f"Erro: {e}")
                    else:
                        print("Animal inválido.")

        elif opcao == "2":
            print("\nModo Administrador:")
            print(admin.rastrear_atividades())
            print(f"Animais tratados: {admin.contar_animais_tratados()}")

        elif opcao == "3":
            # Salvar dados
            try:
                animais_data = [{"classe": type(a).__name__, "nome": a.nome} for a in animais]
                tratadores_data = [{"nome": t.nome} for t in tratadores]
                salvar_dados(animais_data, "animais.json")
                salvar_dados(tratadores_data, "tratadores.json")
                # Salvar logs
                with open("logs.txt", "w") as f:
                    f.write(admin.rastrear_atividades())
                print("Dados salvos. Saindo...")
                break
            except IOError as e:
                print(f"Erro ao salvar: {e}")
        else:
            print("Opção inválida.")


# main - program
if __name__ == "__main__":
    main()