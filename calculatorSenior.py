# Importar la constante PI
from math import pi
from typing import Callable, List, Dict, Tuple

def calculateArea(input_text: List[str], formula: Callable[..., float]) -> float:
    """
    Función que calcula el área según los parámetros que se le pasa.

    input_text es una lista de parámetros para el cálculo de la forma del objeto a calcular el área
    formula es la función que contiene la lógica de cómo calcular el área de dicha forma
    """
    inputs = [float(input(f"Enter the {text}: ")) for text in input_text]
    return formula(*inputs)

option = int(input("Select the shape:\n1. Square\n2. Rectangle\n3. Triangle\n4. Circle\n5. Quit\n"))

shapes: Dict[int, Tuple[List[str], Callable]] = {
    1: (["side"], lambda side: side * side),
    2: (["length", "width"], lambda length, width: length * width),
    3: (["height", "base"], lambda height, base: (height * base)/2),
    4: (["radius"], lambda radius: pi * radius * radius)
}

if option in shapes:
    print(f"The result of your option is: {calculateArea(shapes[option][0], shapes[option][1])}")
else:
    print("You quit the program")