import os, re, glob, pandas as pd

results_dir = "results"
data = []
for f in glob.glob(f"{results_dir}/fanout_test_*_run*_stats.csv"):
    m = re.search(r'fanout_test_(\d+)_run(\d+)_stats\.csv', os.path.basename(f))
    if not m:
        continue
    param, run = int(m[1]), int(m[2])
    inst_file = f"{results_dir}/instances_fanout_{param}_run{run}.txt"
    nb = int(open(inst_file).read().strip()) if os.path.exists(inst_file) else 0
    df = pd.read_csv(f)
    row = df[df['Name'] == "/api/timeline"]
    if not row.empty:
        avg = row.iloc[0]['Average Response Time']
        failed = 1 if row.iloc[0]['Failure Count'] > 0 else 0
        data.append([param, avg, run, failed, nb])

pd.DataFrame(data, columns=["PARAM","AVG_TIME","RUN","FAILED","NB instances"])\
  .sort_values(["PARAM","RUN"])\
  .to_csv("fanout.csv", sep=";", index=False)
print("fanout.csv créé.")
