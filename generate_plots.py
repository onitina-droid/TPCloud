import pandas as pd
import matplotlib.pyplot as plt

# ---- Graphique pour la concurrence (conc.png) ----
df_conc = pd.read_csv('conc.csv', sep=';')
# Grouper par PARAM pour calculer moyenne et écart-type des AVG_TIME
stats_conc = df_conc.groupby('PARAM')['AVG_TIME'].agg(['mean', 'std']).reset_index()
stats_conc.columns = ['PARAM', 'mean', 'std']

plt.figure(figsize=(10, 6))
bars = plt.bar(stats_conc['PARAM'].astype(str), stats_conc['mean'], yerr=stats_conc['std'],
               capsize=5, color='skyblue', edgecolor='navy')
plt.xlabel('Nombre d\'utilisateurs simultanés', fontsize=12)
plt.ylabel('Temps de réponse moyen (ms)', fontsize=12)
plt.title('Performance de la timeline en fonction de la charge (concurrence)', fontsize=14)
plt.grid(axis='y', linestyle='--', alpha=0.7)
# Ajouter les valeurs des moyennes au-dessus des barres
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 5,
             f'{height:.1f} ms', ha='center', va='bottom', fontsize=9)
plt.tight_layout()
plt.savefig('conc.png', dpi=150)
plt.close()
print("Graphique conc.png généré.")

# ---- Graphique pour le fanout (fanout.png) ----
df_fanout = pd.read_csv('fanout.csv', sep=';')
stats_fanout = df_fanout.groupby('PARAM')['AVG_TIME'].agg(['mean', 'std']).reset_index()
stats_fanout.columns = ['PARAM', 'mean', 'std']

plt.figure(figsize=(10, 6))
bars = plt.bar(stats_fanout['PARAM'].astype(str), stats_fanout['mean'], yerr=stats_fanout['std'],
               capsize=5, color='lightgreen', edgecolor='darkgreen')
plt.xlabel('Nombre de followees (fanout)', fontsize=12)
plt.ylabel('Temps de réponse moyen (ms)', fontsize=12)
plt.title('Impact du fanout sur le temps de réponse de la timeline', fontsize=14)
plt.grid(axis='y', linestyle='--', alpha=0.7)
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 5,
             f'{height:.1f} ms', ha='center', va='bottom', fontsize=9)
plt.tight_layout()
plt.savefig('fanout.png', dpi=150)
plt.close()
print("Graphique fanout.png généré.")
