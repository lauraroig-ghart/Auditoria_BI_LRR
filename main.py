import sys
import os
import pandas as pd

# Assegurar encoding UTF-8 a Windows
os.system("chcp 65001 > nul")


# Afegir ruta del projecte (py)
sys.path.append(os.path.dirname(__file__))


# Crear carpeta resultats si no existeix 
os.makedirs("resultats", exist_ok=True)


from auditor import AuditorEstrategic
from accions import generar_accions
from estilador import ressaltar_estil
from utils import seleccionar_fitxer
from emoji_utils import adaptar_text

# Forçar stdout a UTF-8 si és possible
try:
    sys.stdout.reconfigure(encoding='utf-8')
except:
    pass


if __name__ == "__main__":
    # Seleccionar fitxer
    df, nom_fitxer = seleccionar_fitxer()

    from utils import arreglar_caracters
    df = arreglar_caracters(df)

    if df is None:
        print("No s'ha seleccionat cap fitxer.")
        raise SystemExit

    # Executar auditoria
    motor = AuditorEstrategic(df, nom_fitxer)
    df_res, t100, t_rev = motor.executar_auditoria()

    # Generar accions detallades
    df_accions = generar_accions(df_res)

    print(adaptar_text("✔️ Auditoria finalitzada.\n"))

    # Mostrar taula estilada
    try:
        from IPython.display import display
        display(df_res.style.map(ressaltar_estil))
    except:
        print(df_res)

    # Mostrar accions obligatòries
    print("\nACCIONS 100% OBLIGATÒRIES:")
    if not t100:
        print(" - Cap obligació detectada.")
    else:
        for t in t100:
            print(" -", adaptar_text(t))

    # Mostrar suggeriments
    print("\nSUGGERIMENTS DE REVISIÓ:")
    if not t_rev:
        print(" - Cap suggeriment.")
    else:
        for t in t_rev:
            print(" -", adaptar_text(t))

    # MOSTRAR ACCIONS DETALLADES 
    print("\nACCIONS DETALLADES PER COLUMNA:")
    if df_accions.empty:
        print(" - Cap acció generada.")
    else:
        for accio in df_accions["Acció Recomanada"]:
            print(" -", adaptar_text(accio))

    # Carpeta on es troba el fitxer seleccionat 
    carpeta_origen = os.path.dirname(nom_fitxer) # Nom base sense extensió 
    nom_base = os.path.splitext(os.path.basename(nom_fitxer))[0] 
    # Ruta final de sortida 
    out = os.path.join(carpeta_origen, f"{nom_base}_AUDITORIA.xlsx") 

    # Exportar Excel final    
    with pd.ExcelWriter(out, engine="openpyxl") as writer:
        df_res.to_excel(writer, sheet_name="Diagnòstic", index=False)
        df_accions.to_excel(writer, sheet_name="Accions", index=False)
        df.to_excel(writer, sheet_name="Dades Originals", index=False)

    print("Directori actual:", os.getcwd())
    print(adaptar_text(f"\nℹ️ Fitxer generat: {out}"))
