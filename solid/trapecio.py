from figuras import Figura


class Trapecio(Figura):
    """Nueva figura: se agrega sin modificar figuras.py ni reporte.py."""

    def __init__(self, base_mayor, base_menor, altura):
        self.base_mayor = base_mayor
        self.base_menor = base_menor
        self.altura = altura

    def nombre(self):
        return f"Trapecio ({self.base_mayor}, {self.base_menor}, {self.altura})"

    def area(self):
        return (self.base_mayor + self.base_menor) * self.altura / 2
