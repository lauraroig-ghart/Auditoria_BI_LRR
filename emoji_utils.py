def consola_accepta_emojis():
    """
    Retorna True si la consola pot imprimir emojis sense error.
    """
    try:
        print("✔️", end="", flush=True)
        return True
    except:
        return False


SUPORT_EMOJIS = consola_accepta_emojis()

# Mapes d'emojis → text alternatiu
EMOJI_MAP = {
    "🔍": "[Fuzzy]",
    "🆔": "[DNI]",
    "📧": "[Email]",
    "📞": "[Telèfon]",
    "📮": "[CP]",
    "📈": "[Atípics]",
    "📑": "[Columna idèntica]",
    "⚠️": "[Dummy]",
    "🔴": "[ERROR]",
    "🟠": "[AVÍS]",
    "⚪": "[OK]"
}

# ---------------------------------------------------------
# GESTIÓ DE TEXTOS I EMOJIS PER A L'AUDITOR
# ---------------------------------------------------------

def adaptar_text(text: str) -> str:
    """
    Normalitza el text perquè no trenqui la sortida:
    - Substitueix apòstrofs simples per apòstrofs tipogràfics
    - Assegura que els emojis no es trenquin
    - Evita problemes d'encoding en Jupyter i Power BI
    """

    if not isinstance(text, str):
        text = str(text)

    # Apòstrof tipogràfic per evitar errors en cadenes
    text = text.replace("'", "’")

    # Normalització bàsica d'espais
    text = text.replace("  ", " ")

    # Garantir que no hi ha caràcters invisibles
    text = text.replace("\u200b", "")  # zero-width space
    text = text.replace("\ufeff", "")  # BOM

    return text


