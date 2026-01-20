import pandas as pd
from emoji_utils import adaptar_text

def generar_accions(df_res: pd.DataFrame) -> pd.DataFrame:
    accions = []

    for _, fila in df_res.iterrows():
        col = fila["Columna"]
        nom = f"'{col}'"

        # 🔴 Errors crítics
        if fila["Tipus Mixt?"] == "SÍ":
            accions.append(adaptar_text(
                f"🔴 {nom}: la columna conté tipus mixtos (text i números). "
                f"Això provoca errors en Power BI i duplicitats. Cal unificar el tipus."
            ))

        if fila["Espais"] == "SÍ":
            accions.append(adaptar_text(
                f"🔴 {nom}: conté espais al principi o al final. "
                f"Això genera valors duplicats invisibles i errors en filtres."
            ))

        if fila["Espais Dobles"] == "SÍ":
            accions.append(adaptar_text(
                f"🔴 {nom}: conté espais dobles. "
                f"Provoca valors aparentment diferents però realment iguals."
            ))

        if fila["Dummy?"] == "SÍ":
            accions.append(adaptar_text(
                f"🔴 {nom}: conté valors dummy (test/demo/xxx). "
                f"Això distorsiona mètriques i informes."
            ))

        for etiqueta, camp in [
            ("DNI", "Val. DNI"),
            ("Email", "Val. Email"),
            ("Telèfon", "Val. Telf"),
            ("CP", "Val. CP")
        ]:
            v = fila[camp]
            if v not in ["-", ""]:
                ok, total = v.split("/")
                if ok != total:
                    accions.append(adaptar_text(
                        f"🔴 {nom}: {int(total)-int(ok)} {etiqueta}s incorrectes. "
                        f"Això afecta comunicacions, informes i integracions."
                    ))

        if fila["Buits (%)"] >= 50:
            accions.append(adaptar_text(
                f"🔴 {nom}: més del 50% de valors buits. "
                f"La columna no és fiable i pot contaminar informes."
            ))

        if fila["Columna Idèntica?"] == "SÍ":
            accions.append(adaptar_text(
                f"🔴 {nom}: és idèntica a una altra columna. "
                f"Cal eliminar duplicats estructurals."
            ))

        # 🟠 Suggeriments
        if fila["Split"] != "No":
            accions.append(adaptar_text(
                f"🟠 {nom}: conté separadors ({fila['Split']}). "
                f"Considera dividir la informació en diverses columnes."
            ))

        if fila["Atípics"] > 0:
            accions.append(adaptar_text(
                f"🟠 {nom}: {fila['Atípics']} valors atípics. "
                f"Poden ser errors de picatge o casos excepcionals."
            ))

        if fila["Sospita"] != "No":
            accions.append(adaptar_text(
                f"🟠 {nom}: valors molt semblants detectats ({fila['Sospita']}). "
                f"Revisa si cal unificar criteris."
            ))

        if 0 < fila["Buits (%)"] < 50:
            accions.append(adaptar_text(
                f"🟠 {nom}: té buits parcials. "
                f"Revisa si cal completar informació."
            ))

        if fila["Duplicats"] > 0:
            accions.append(adaptar_text(
                f"🟠 {nom}: {fila['Duplicats']} valors duplicats. "
                f"Revisa si cal consolidar informació."
            ))

        if fila["Constant?"] == "SÍ":
            accions.append(adaptar_text(
                f"🟠 {nom}: és una columna constant. "
                f"Probablement no aporta valor analític."
            ))

        if fila["Booleà?"] == "SÍ":
            accions.append(adaptar_text(
                f"🟠 {nom}: columna booleana detectada. "
                f"Assegura codificació coherent (Sí/No, 0/1...)."
            ))

        if fila["Suggeriment Tipus"] != "-":
            accions.append(adaptar_text(
                f"🟠 {nom}: suggeriment de tipus → {fila['Suggeriment Tipus']}. "
                f"Això pot millorar rendiment i qualitat."
            ))

    return pd.DataFrame({"Acció Recomanada": accions})
