
from pathlib import Path
from sklearn.model_selection import train_test_split
import shutil
import random

BASE_DIR = Path(__file__).resolve().parent.parent
SOURCE_DIR = BASE_DIR / "filtered_dataset"
OUTPUT_DIR = BASE_DIR / "RVM-Classification"

CATEGORIAS = [
    "BOTELLA_PLASTICA",
    "LATA",
    "CARTON",
    "VIDRIO"
]

EXTENSIONES = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

SEED = 42


def distribuir_imagenes(imagenes):
    # 70% entrenamiento y 30% temporal
    train, temporal = train_test_split(
        imagenes,
        test_size=0.30,
        random_state=SEED
    )

    # Del 30% restante: 20% validación y 10% prueba
    val, test = train_test_split(
        temporal,
        test_size=1/3,
        random_state=SEED
    )

    return train, val, test


def main():
    random.seed(SEED)

    for categoria in CATEGORIAS:
        carpeta = SOURCE_DIR / categoria

        imagenes = [
            archivo for archivo in carpeta.rglob("*")
            if archivo.is_file()
            and archivo.suffix.lower() in EXTENSIONES
        ]

        train, val, test = distribuir_imagenes(imagenes)

        conjuntos = {
            "train": train,
            "val": val,
            "test": test
        }

        for conjunto, archivos in conjuntos.items():
            destino = OUTPUT_DIR / conjunto / categoria
            destino.mkdir(parents=True, exist_ok=True)

            for archivo in archivos:
                shutil.copy2(
                    archivo,
                    destino / archivo.name
                )

        print(f"\n{categoria}")
        print(f"Train: {len(train)}")
        print(f"Val:   {len(val)}")
        print(f"Test:  {len(test)}")

    print("\nDataset preparado correctamente.")


if __name__ == "__main__":
    main()
