class Recinto:
    def __init__(self, id_recinto, animal):
        self._id_recinto = id_recinto
        self._animal = animal

    @property
    def id_recinto(self):
        return self._id_recinto

    def limpar(self):
        return f"limpou o recinto {self._id_recinto} do animal {self._animal.nome}."