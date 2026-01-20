import re
import numpy as np
from difflib import SequenceMatcher

import pandas as pd

# ---------------------------------------------------------
# VALIDACIONS SEMÀNTIQUES
# ---------------------------------------------------------

def es_dni_valid(x):
    if not isinstance(x, str):
        return False
    x = x.strip().upper()
    if len(x) != 9:
        return False
    nums, lletra = x[:8], x[8:]
    if not nums.isdigit():
        return False
    lletres = "TRWAGMYFPDXBNJZSQVHLCKE"
    return lletra == lletres[int(nums) % 23]


def es_email_valid(x):
    if not isinstance(x, str):
        return False
    x = x.strip()
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", x))


def es_telf_valid(x):
    if not isinstance(x, str):
        return False
    x = x.strip()
    return x.isdigit() and 9 <= len(x) <= 12


def es_cp_valid(x):
    if not isinstance(x, str):
        return False
    x = x.strip()
    return x.isdigit() and len(x) == 5


# ---------------------------------------------------------
# TIPUS SUGGERIT
# ---------------------------------------------------------


def suggerir_tipus(serie):

    # 1. Detectar números
    try:
        serie.astype(float)
        return "Número"
    except:
        pass

    # 2. Detectar dates sense warnings
    try:
        vals = serie.dropna().astype(str)
        vals = vals[vals.str.contains(r"\d", regex=True)]

        if len(vals) > 0:
            pd.to_datetime(vals, errors="raise", dayfirst=True)
            return "Data"
    except:
        pass

    # 3. Detectar booleans
    valors = serie.astype(str).str.lower().unique()
    if set(valors).issubset({"sí", "si", "no", "true", "false", "0", "1"}):
        return "Booleà"

    # 4. Per defecte → Text
    return "Text"


# ---------------------------------------------------------
# DUMMY
# ---------------------------------------------------------

def detectar_dummy(serie, col):
    valors = serie.astype(str).str.lower().unique()
    dummy_words = ["test", "demo", "xxx", "aaaa", "null", "prova"]
    return "SÍ" if any(d in v for v in valors for d in dummy_words) else "No"


# ---------------------------------------------------------
# CONSTANT
# ---------------------------------------------------------

def detectar_constant(serie):
    return "SÍ" if serie.astype(str).nunique() == 1 else "No"


# ---------------------------------------------------------
# BOOLEÀ
# ---------------------------------------------------------

def detectar_boolea(serie):
    valors = serie.astype(str).str.lower().unique()
    return "SÍ" if set(valors).issubset({"sí", "si", "no", "true", "false", "0", "1"}) else "No"


# ---------------------------------------------------------
# OUTLIERS
# ---------------------------------------------------------

def calcular_atipics(serie):
    try:
        s = serie.astype(float)
    except:
        return 0
    q1, q3 = np.percentile(s, [25, 75])
    iqr = q3 - q1
    low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    return int(((s < low) | (s > high)).sum())


# ---------------------------------------------------------
# COLUMNES IDÈNTIQUES
# ---------------------------------------------------------

def detectar_columnes_identiques(df):
    iguals = {}
    cols = df.columns
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            if df[cols[i]].astype(str).tolist() == df[cols[j]].astype(str).tolist():
                iguals[cols[j]] = cols[i]
    return iguals


# ---------------------------------------------------------
# FUZZY MATCHING
# ---------------------------------------------------------

def fuzzy_detect(serie):
    vals = serie.dropna().astype(str).unique()

    # Si són dates → no aplicar fuzzy
    try:
        # Filtrar només valors que contenen números (evita warnings)
        vals_dates = pd.Series(vals).dropna().astype(str)
        vals_dates = vals_dates[vals_dates.str.contains(r"\d", regex=True)]

        if len(vals_dates) > 0:
            pd.to_datetime(vals_dates, errors="raise", dayfirst=True)
            return "No"
    except:
        pass

    similars = []
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            ratio = SequenceMatcher(None, vals[i], vals[j]).ratio()
            if 0.80 < ratio < 1:
                similars.append(f"{vals[i]} ≈ {vals[j]}")
    return "; ".join(similars) if similars else "No"


