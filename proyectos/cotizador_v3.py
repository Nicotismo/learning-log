def calcular_area(largo, ancho):
    return largo * ancho

def costo_total(*costos):          # costos = tupla con todos los valores
    total = 0
    for costo in costos:           # costo (singular) recorre costos
        total = total + costo
    return total                   

def resumen(**datos):
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")

area = calcular_area(10, 8)
material = area * 45000
total = costo_total(material, 1200000, 300000)
cotizaciones = [5100000, 4800000, 6200000]

def es_cara(total):
    return total > 5000000