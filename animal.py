from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nome, especie):
        self._nome = nome  # Encapsulamento
        self._especie = especie

    @property
    def nome(self):
        return self._nome

    @property
    def especie(self):
        return self._especie

    @abstractmethod
    def alimentar(self):
        pass  # Polimorfismo

    @abstractmethod
    def tratar(self):
        pass  # Polimorfismo

    def banho_sol(self):
        return f"{self._nome} está tomando banho de sol."

class Leao(Animal):
    def __init__(self, nome):
        super().__init__(nome, "Leão")

    def alimentar(self):
        return f"Alimentando {self._nome} com carne fresca."

    def tratar(self):
        return f"Tratando {self._nome} com cuidados para grandes felinos."

class Macaco(Animal):
    def __init__(self, nome):
        super().__init__(nome, "Macaco")

    def alimentar(self):
        return f"Alimentando {self._nome} com frutas e nozes."

    def tratar(self):
        return f"Tratando {self._nome} com enriquecimento ambiental."

class Ave(Animal):
    def __init__(self, nome):
        super().__init__(nome, "Ave")

    def alimentar(self):
        return f"Alimentando {self._nome} com sementes e insetos."

    def tratar(self):
        return f"Tratando {self._nome} com verificação de penas."