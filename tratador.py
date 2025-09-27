from collections import deque
import datetime

class Tratador:
    def __init__(self, nome):
        self._nome = nome
        self._tarefas = deque()  # Fila para cronograma de tarefas

    @property
    def nome(self):
        return self._nome

    def adicionar_tarefa(self, tarefa):
        self._tarefas.append(tarefa)

    def executar_proxima_tarefa(self):
        if self._tarefas:
            tarefa = self._tarefas.popleft()
            resultado = tarefa()
            tempo = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            return f"{tempo} - {self._nome} executou: {resultado}"
        else:
            raise ValueError("Nenhuma tarefa pendente.")

    def tratar_animal(self, animal, admin):
        log = f"{self._nome} tratou {animal.nome}: {animal.tratar()}"
        admin.adicionar_log(log)
        return log

    def alimentar_animal(self, animal, admin):
        log = f"{self._nome} alimentou {animal.nome}: {animal.alimentar()}"
        admin.adicionar_log(log)
        return log

    def limpar_recinto(self, recinto, admin):
        log = f"{self._nome} {recinto.limpar()}"
        admin.adicionar_log(log)
        return log

    def banho_sol_animal(self, animal, admin):
        log = f"{self._nome} proporcionou banho de sol para {animal.nome}: {animal.banho_sol()}"
        admin.adicionar_log(log)
        return log