# Auditoria_BI_LRR
Eina automàtica d’auditoria de dades per a fitxers Excel/CSV desenvolupada en Python. Inclou validacions avançades, detecció d’errors, identificació de valors gairebé duplicats mitjançant fuzzy matching i generació d’informes  estructurats en excel per millorar la qualitat de les dades abans d’utilitzar-les en processos analítics o Power BI.


# 🧹 Auditoria Automàtica de Dades (Excel/CSV) amb Python

Aquesta eina realitza una auditoria completa i automàtica de dades provinents de fitxers **Excel** o **CSV**, amb l’objectiu de detectar errors, inconsistències i problemes de qualitat abans de carregar-los a **Power BI** o altres processos analítics.

Inclou validacions semàntiques, detecció d’anomalies, fuzzy matching, suggeriments de tipus de dades i generació d’un informe final en Excel amb estils i ressaltats.

---

## ✨ Funcionalitats principals

### ✔️ **Validacions semàntiques**
L’eina comprova automàticament:

- **DNI**: format correcte i lletra vàlida  
- **Email**: estructura correcta  
- **Telèfon**: longitud i dígits  
- **Codi Postal**: format de 5 dígits  
- **Dates**: validació robusta (formats ES/EN)

---

### ✔️ **Detecció d’errors i inconsistències**
L’auditoria identifica:

- Valors **dummy** (test, demo, xxx…)  
- Espais al principi/final  
- Espais dobles  
- Separadors sospitosos (| , ;)  
- Columnes **constants**  
- Columnes **idèntiques**  
- Valors **duplicats**  
- Valors **nuls** mal formats  
- **Outliers** numèrics  
- Valors atípics en preus, telèfons, etc.

---

### ✔️ **Fuzzy Matching (detecció de valors gairebé iguals)**
Detecta valors textuals molt semblants, com ara:
"Laura García" ≈ "Laura Garcia"
"anna@example.com" ≈ "ana@example.com"


Això ajuda a trobar duplicats semàntics que no són exactes.

---

### ✔️ **Suggeriment de tipus de dades**
Per a cada columna, l’eina suggereix si hauria de ser:

- Número  
- Data  
- Text  
- Booleà  

Ajudant a normalitzar i preparar les dades per a BI.

---

### ✔️ **Informe final en Excel**
L’eina genera un fitxer Excel amb:

- Columnes ressaltades segons errors  
- Comentaris i accions recomanades  
- Fulls separats per:
  - Accions obligatòries  
  - Suggeriments de revisió  
  - Accions detallades per columna  

Tot amb estils i formatació visual.

---

## 🚀 Com utilitzar l’eina

1️⃣ Instal·lar dependències
Només requereix llibreries estàndard:

bash
pip install pandas numpy openpyxl

2️⃣ Executar l’script principal
Des de terminal, PowerShell o Jupyter:

bash
python main.py

3️⃣ Seleccionar el fitxer Excel/CSV
Apareixerà un selector de fitxers.
Només cal triar el fitxer que vols auditar.

4️⃣ Informe de resultats
L’eina generarà:
Un informe a la consola
Un Excel amb l'auditoria 
Accions obligatòries i suggeriments a realitzar abans d'utilitzar-les en Power BI
