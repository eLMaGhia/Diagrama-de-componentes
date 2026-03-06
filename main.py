from ui.interfaz import pedir_datos
from api.conexion import obtener_datos

def main():
    departamento, limite = pedir_datos()
    
    df = obtener_datos(departamento, limite)
    
    print("\nResultados:\n")
    for index, fila in df.iterrows():
        print(
        "Ciudad: {} \t\t| Departamento: {} \t\t| Edad: {} \t\t| Tipo: {} \t\t| Estado: {}".format(
            fila["Ciudad"],
            fila["Departamento"],
            fila["Edad"],
            fila["Tipo"],
            fila["Estado"]
        )
    )
    

    

if __name__ == "__main__":
    main()