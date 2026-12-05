from figuras import Circulo, Rectangulo, Triangulo
from reporte import ReporteAreas
from trapecio import Trapecio

figuras = [Circulo(5), Rectangulo(4, 6), Triangulo(3, 8), Trapecio(5, 3, 4)]
ReporteAreas().mostrar(figuras)
