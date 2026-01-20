import pandas as pd

from validacions import (
    es_dni_valid,
    es_telf_valid,
    es_cp_valid,
    es_email_valid,
    suggerir_tipus,
    fuzzy_detect,
    detectar_columnes_identiques,
    detectar_dummy,
    detectar_constant,
    detectar_boolea,
    calcular_atipics,
)

from emoji_utils import adaptar_text


class AuditorEstrategic:
    def __init__(self, df: pd.DataFrame, nom_fitxer: str):
        self.df = df
        self.nom_fitxer = nom_fitxer

    # ---------------------------------------------------------
    # SEMÀFOR PROFESSIONAL
    # ---------------------------------------------------------
    @staticmethod
    def _semafor(fila):
        errors_critics = [
            fila["Tipus Mixt?"] == "SÍ",
            fila["Espais"] == "SÍ",
            fila["Espais Dobles"] == "SÍ",
            fila["Dummy?"] == "SÍ",
            fila["Buits (%)"] >= 50,
            fila["Columna Idèntica?"] == "SÍ",
        ]

        for camp in ["Val. DNI", "Val. Email", "Val. Telf", "Val. CP"]:
            v = fila[camp]
            if v not in ["-", ""]:
                try:
                    ok, total = v.split("/")
                    if ok != total:
                        errors_critics.append(True)
                except:
                    pass

        if any(errors_critics):
            return "🔴"

        suggeriments = [
            fila["Split"] != "No",
            fila["Atípics"] > 0,
            fila["Sospita"] != "No",
            0 < fila["Buits (%)"] < 50,
            fila["Constant?"] == "SÍ",
            fila["Booleà?"] == "SÍ",
            fila["Duplicats"] > 0,
            fila["Suggeriment Tipus"] != "-",
        ]

        if any(suggeriments):
            return "🟠"

        return "⚪"

    # ---------------------------------------------------------
    # EXECUCIÓ DE L’AUDITORIA
    # ---------------------------------------------------------
    def executar_auditoria(self):
        resum = []
        t100 = []   # Accions obligatòries
        t_rev = []  # Suggeriments

        col_id = detectar_columnes_identiques(self.df)

        for col in self.df.columns:
            serie_raw = self.df[col]
            serie = serie_raw.dropna()
            nom = col.lower()

            pct_nuls = round((serie_raw.isnull().sum() / len(self.df)) * 100, 1)
            tipus_mixt = "SÍ" if serie.apply(lambda x: type(x).__name__).nunique() > 1 else "No"

            str_serie = serie_raw.astype(str)
            espais = "SÍ" if str_serie.str.strip().ne(str_serie).any() else "No"
            espais_dobles = "SÍ" if str_serie.str.contains(r"\s{2,}", regex=True).any() else "No"

            seps = [s for s in ["/", "|", "-", ";", ","] if str_serie.str.contains(s, regex=False).any()]
            split_sug = f"Per {seps}" if seps else "No"

            duplicats = int(serie.duplicated().sum())

            dummy_flag = detectar_dummy(serie_raw, col)
            constant_flag = detectar_constant(serie_raw)
            bool_flag = detectar_boolea(serie_raw)

            val_dni = val_email = val_telf = val_cp = "-"

            # VALIDACIONS SEMÀNTIQUES
            if "dni" in nom or "nif" in nom:
                ok = int(serie.apply(es_dni_valid).sum())
                val_dni = f"{ok}/{len(serie)}"
                if ok < len(serie):
                    t100.append(adaptar_text(
                        f"🆔 '{col}': {len(serie)-ok} DNIs incorrectes. "
                        f"Això impedeix validar identitats i pot generar errors legals o fiscals."
                    ))

            if "email" in nom or "correo" in nom:
                ok = int(serie.apply(es_email_valid).sum())
                val_email = f"{ok}/{len(serie)}"
                if ok < len(serie):
                    t100.append(adaptar_text(
                        f"📧 '{col}': {len(serie)-ok} emails incorrectes. "
                        f"Els correus no vàlids impedeixen comunicacions i automatitzacions."
                    ))

            if "tel" in nom or "mov" in nom:
                ok = int(serie.apply(es_telf_valid).sum())
                val_telf = f"{ok}/{len(serie)}"
                if ok < len(serie):
                    t100.append(adaptar_text(
                        f"📞 '{col}': {len(serie)-ok} telèfons incorrectes. "
                        f"Els números mal formats impedeixen contactes i integracions."
                    ))

            if "cp" in nom or "postal" in nom:
                ok = int(serie.apply(es_cp_valid).sum())
                val_cp = f"{ok}/{len(serie)}"
                if ok < len(serie):
                    t100.append(adaptar_text(
                        f"📮 '{col}': {len(serie)-ok} codis postals incorrectes. "
                        f"Això afecta mapes, segmentacions i informes geogràfics."
                    ))

            # OUTLIERS
            atipics = calcular_atipics(serie_raw)
            if atipics > 0:
                t_rev.append(adaptar_text(
                    f"📈 '{col}': {atipics} valors atípics detectats. "
                    f"Poden ser errors de picatge o casos excepcionals; cal revisar-los."
                ))

            # FUZZY MATCHING
            fuzzy = fuzzy_detect(serie_raw.astype(str)) if serie_raw.dtype == "object" else "No"
            if fuzzy != "No":
                t_rev.append(adaptar_text(
                    f"🔍 '{col}': valors molt semblants detectats ({fuzzy}). "
                    f"Això pot indicar duplicats semàntics que cal unificar."
                ))

            # SUGGERIMENT DE TIPUS
            sugg_tipus = suggerir_tipus(serie_raw)

            # NULS
            if pct_nuls >= 50:
                t100.append(adaptar_text(
                    f"⚠️ '{col}': més del 50% de valors buits. "
                    f"La columna no és fiable i pot contaminar informes."
                ))

            elif pct_nuls > 0:
                t_rev.append(adaptar_text(
                    f"ℹ️ '{col}': té {pct_nuls}% de valors buits. "
                    f"Revisa si cal completar informació."
                ))

            # COLUMNES IDÈNTIQUES
            col_identica = "SÍ" if col in col_id else "No"
            if col_identica == "SÍ":
                t100.append(adaptar_text(
                    f"📑 '{col}': és idèntica a '{col_id[col]}'. "
                    f"Cal eliminar una de les dues per evitar duplicació de dades."
                ))

            # DUMMY
            if dummy_flag == "SÍ":
                t100.append(adaptar_text(
                    f"⚠️ '{col}': conté valors dummy o de prova (test/demo/xxx). "
                    f"Això pot distorsionar mètriques i informes."
                ))

            # ESPAIS
            if espais == "SÍ":
                t100.append(adaptar_text(
                    f"⚠️ '{col}': conté espais al principi o al final. "
                    f"Això genera duplicats invisibles i errors en filtres."
                ))

            # ESPAIS DOBLES
            if espais_dobles == "SÍ":
                t100.append(adaptar_text(
                    f"⚠️ '{col}': conté espais dobles. "
                    f"Això pot provocar valors aparentment diferents però semànticament iguals."
                ))

            # DUPLICATS
            if duplicats > 0:
                t_rev.append(adaptar_text(
                    f"ℹ️ '{col}': té {duplicats} valors duplicats. "
                    f"Revisa si cal consolidar informació."
                ))

            # CONSTANT
            if constant_flag == "SÍ":
                t_rev.append(adaptar_text(
                    f"ℹ️ '{col}': és una columna constant. "
                    f"Probablement no aporta valor analític."
                ))

            # BOOLEÀ
            if bool_flag == "SÍ":
                t_rev.append(adaptar_text(
                    f"ℹ️ '{col}': columna booleana detectada. "
                    f"Assegura que els valors siguin coherents (Sí/No, 0/1...)."
                ))

            # TIPUS SUGGERIT
            if sugg_tipus != "-":
                t_rev.append(adaptar_text(
                    f"ℹ️ '{col}': suggeriment de tipus → {sugg_tipus}. "
                    f"Això pot millorar rendiment i qualitat de dades."
                ))

            # RESUM PER COLUMNA
            resum.append({
                "Columna": col,
                "Buits (%)": pct_nuls,
                "Tipus Mixt?": tipus_mixt,
                "Split": split_sug,
                "Espais": espais,
                "Espais Dobles": espais_dobles,
                "Duplicats": duplicats,
                "Val. DNI": val_dni,
                "Val. Email": val_email,
                "Val. Telf": val_telf,
                "Val. CP": val_cp,
                "Atípics": atipics,
                "Sospita": fuzzy,
                "Suggeriment Tipus": sugg_tipus,
                "Dummy?": dummy_flag,
                "Constant?": constant_flag,
                "Booleà?": bool_flag,
                "Columna Idèntica?": col_identica
            })

        df = pd.DataFrame(resum)
        df["Semàfor"] = df.apply(self._semafor, axis=1)
        ordre = ["Semàfor", "Columna"] + [c for c in df.columns if c not in ["Semàfor", "Columna"]]
        df = df[ordre]

        return df, t100, t_rev
