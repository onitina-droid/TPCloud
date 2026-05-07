import os
import re
import pandas as pd
import glob

RESULTS_DIR = "results"
OUTPUT_FILE = "conc.csv"
ENDPOINT_NAME = "/api/timeline"

pattern = os.path.join(RESULTS_DIR, "conc_test_*_run*_stats.csv")
files = glob.glob(pattern)

data_rows = []

for filepath in sorted(files):
    filename = os.path.basename(filepath)
    match = re.search(r'conc_test_(\d+)_run(\d+)_stats\.csv', filename)
    if not match:
        continue
    param = int(match.group(1))
    run = int(match.group(2))

    # Lire le fichier d'instances correspondant
    inst_file = os.path.join(RESULTS_DIR, f"instances_{param}_run{run}.txt")
    if os.path.exists(inst_file):
        with open(inst_file, 'r') as f:
            nb_instances = int(f.read().strip())
    else:
        print(f"Attention : fichier d'instances manquant pour {param} run {run}, mettez la valeur manuellement ou ignorez")
        continue

    # Lire le fichier stats de Locust
    df = pd.read_csv(filepath)
    row = df[df['Name'] == ENDPOINT_NAME]
    if row.empty:
        print(f"Endpoint {ENDPOINT_NAME} non trouvé dans {filename}")
        continue

    avg_time = row.iloc[0]['Average Response Time']
    failure_count = row.iloc[0]['Failure Count']
    failed = 1 if failure_count > 0 else 0

    data_rows.append({
        "PARAM": param,
        "AVG_TIME": avg_time,
        "RUN": run,
        "FAILED": failed,
        "NB instances": nb_instances
    })

# Créer le DataFrame final
df_out = pd.DataFrame(data_rows)
df_out = df_out.sort_values(['PARAM', 'RUN'])
df_out.to_csv(OUTPUT_FILE, sep=';', index=False, encoding='utf-8')
print(f"Fichier {OUTPUT_FILE} généré avec {len(df_out)} lignes.")
