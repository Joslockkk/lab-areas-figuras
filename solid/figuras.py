import math
from abc import ABC, abstractmethod


class Figura(ABC):
    """Abstracción: toda figura sabe su nombre y calcular su área."""

    @abstractmethod
    def nombre(self):
        ...

    @abstractmethod
    def area(self):
        ...


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def nombre(self):
        return f"Círculo (radio {self.radio})"

    def area(self):
        return math.pi * self.radio ** 2


class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def nombre(self):
        return f"Rectángulo ({self.base} x {self.altura})"

    def area(self):
        return self.base * self.altura


class Triangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def nombre(self):
        return f"Triángulo ({self.base} x {self.altura})"

    def area(self):
        return self.base * self.altura / 2
