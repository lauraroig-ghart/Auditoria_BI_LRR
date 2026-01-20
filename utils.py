import pandas as pd
import os
from tkinter import Tk, filedialog


def seleccionar_fitxer():
    root = Tk(); root.withdraw(); root.attributes("-topmost", True)
    ruta = filedialog.askopenfilename(
        title="Selecciona el fitxer",
        filetypes=[("Dades", "*.xlsx *.csv")]
    )
    root.destroy()

    if not ruta:
        return None, None

    nom_fitxer = os.path.splitext(os.path.basename(ruta))[0]
    ext = os.path.splitext(ruta)[1].lower()

    if ext == ".csv":
        df = pd.read_csv(ruta, sep=None, engine="python").copy()
    else:
        df = pd.read_excel(ruta).copy()

    return df, nom_fitxer


def arreglar_caracters(df):
    substitucions = {
        "Ã¡": "á", "Ã©": "é", "Ã­": "í", "Ã³": "ó", "Ãº": "ú",
        "Ã€": "À", "Ãˆ": "È", "ÃŒ": "Ì", "Ã’": "Ò", "Ã™": "Ù",
        "Ã±": "ñ", "Ã‘": "Ñ",
        "Ã¨": "è", "Ã§": "ç", "Ã²": "ò",
        "â€™": "’", "â€œ": "“", "â€": "”",
        "â€“": "–", "â€”": "—",
        "â€¢": "•", "â€¦": "…",
        "â€˜": "‘", "â€": "†",
        "Â·": "·", "Â¡": "¡", "Â¿": "¿",
        "Â": ""
    }

    def netejar_text(x):
        if not isinstance(x, str):
            return x
        for mal, bo in substitucions.items():
            x = x.replace(mal, bo)
        return x

    for col in df.columns:
        if df[col].dtype == object:
            df[col] = df[col].astype(str).apply(netejar_text)

    return df
