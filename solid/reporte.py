class ReporteAreas:
    """Única responsabilidad: mostrar las áreas de una lista de figuras."""

    def mostrar(self, figuras):
        for figura in figuras:
            print(f"{figura.nombre()}: {figura.area():.2f}")
