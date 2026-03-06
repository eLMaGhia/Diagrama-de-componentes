from sodapy import Socrata
import pandas as pd

def obtener_datos(departamento, limite):

    client = Socrata("www.datos.gov.co", None)

    resultados = client.get(
        "gt2j-8ykr",
        limit=limite,
        departamento_nom=departamento
    )

    df = pd.DataFrame.from_records(resultados)

    columnas = [
    "departamento_nom",
    "ciudad_municipio_nom",
    "edad",
    "sexo",
    "estado",
    "recuperado"
]
    df = df[columnas]
    

    df.columns = [
        "Ciudad",
        "Departamento",
        "Edad",
        "Tipo",
        "Estado",
        "País de procedencia"
    ]

    return df