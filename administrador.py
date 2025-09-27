import datetime

class Administrador:
    def __init__(self):
        self._logs = []  # Lista de logs

    def adicionar_log(self, log):
        tempo = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._logs.append(f"{tempo} - {log}")

    def rastrear_atividades(self):
        if not self._logs:
            return "Nenhuma atividade registrada."
        return "\n".join(self._logs)

    def contar_animais_tratados(self):
        animais_tratados = set()
        for log in self._logs:
            if "tratou" in log:
                # Extrai nome do animal (simplificado)
                partes = log.split("tratou ")
                if len(partes) > 1:
                    animal_nome = partes[1].split(":")[0]
                    animais_tratados.add(animal_nome)
        return len(animais_tratados)