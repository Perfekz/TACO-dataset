
from pathlib import Path
from PIL import Image

# Directorio raíz del repositorio
BASE_DIR = Path(__file__).resolve().parent.parent / "filtered_dataset"

# Categorías que utilizaremos
CATEGORIAS = [
    "BOTELLA_PLASTICA",
    "LATA",
    "CARTON",
    "VIDRIO"
]

# Formatos de imagen permitidos
FORMATOS = {
    ".jpg", ".jpeg", ".png", ".bmp", ".webp"
}


def analizar_categoria(categoria):
    carpeta = BASE_DIR / categoria

    if not carpeta.exists():
        print(f"\n[ERROR] No existe la carpeta: {categoria}")
        return 0, 0

    imagenes = [
        archivo
        for archivo in carpeta.rglob("*")
        if archivo.is_file()
        and archivo.suffix.lower() in FORMATOS
    ]

    validas = 0
    danadas = 0
    resoluciones = {}

    for archivo in imagenes:
        try:
            with Image.open(archivo) as imagen:
                imagen.verify()

            # Abrimos nuevamente para obtener dimensiones
            with Image.open(archivo) as imagen:
                resolucion = imagen.size
                resoluciones[resolucion] = (
                    resoluciones.get(resolucion, 0) + 1
                )

            validas += 1

        except Exception:
            danadas += 1
            print(f"[DAÑADA] {archivo}")

    print(f"\n--- {categoria} ---")
    print(f"Imágenes encontradas: {len(imagenes)}")
    print(f"Imágenes válidas: {validas}")
    print(f"Imágenes dañadas: {danadas}")

    print("Resoluciones más frecuentes:")

    for resolucion, cantidad in sorted(
        resoluciones.items(),
        key=lambda elemento: elemento[1],
        reverse=True
    )[:5]:
        print(f"  {resolucion}: {cantidad} imágenes")

    return validas, danadas


def main():
    total_validas = 0
    total_danadas = 0

    print("================================")
    print("   ANÁLISIS DEL DATASET RVM")
    print("================================")

    for categoria in CATEGORIAS:
        validas, danadas = analizar_categoria(categoria)

        total_validas += validas
        total_danadas += danadas

    print("\n================================")
    print("           RESUMEN")
    print("================================")
    print(f"Total de imágenes válidas: {total_validas}")
    print(f"Total de imágenes dañadas: {total_danadas}")
    print("Carpeta INVALIDO: IGNORADA")
    print("================================")


if __name__ == "__main__":
    main()
