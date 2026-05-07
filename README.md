Les resultats du TP

![Resultat conc](conc.png)

![Resultat fanout](fanout.png)

# Constation des resultats
- Baisse anormale entre 1 et 10 utilisateurs : le temps de réponse passe de 94 ms à 35 ms. C’est contre-intuitif car plus de charge devrait plutôt augmenter la latence. Cette baisse peut s’expliquer par un effet de « warm‑up » : la première requête (1 utilisateur) subit un cold start (démarrage à froid d’une instance App Engine) alors que les tests suivants (10, 20) bénéficient d’instances déjà actives ou de la mise en cache de certaines données.

- Saut brutal à 50 utilisateurs : 621 ms, soit 17 fois plus qu’à 20 utilisateurs. C’est le signe d’un goulot d’étranglement : probablement que le nombre d’instances n’a pas augmenté assez vite ou que la base de données Datastore sature (requêtes IN sur les followers devenant trop lourdes).

- Redescend à 304 ms à 100 utilisateurs : étonnant. Peut‑être que le scaling automatique a déclenché de nouvelles instances entre 50 et 100 utilisateurs, ce qui a momentanément amélioré le temps de réponse avant que la charge ne devienne vraiment élevée.

- Puis 1200 ms à 1000 utilisateurs : valeur élevée, logique pour une forte charge, mais le temps reste dans un ordre de grandeur supportable (1,2 secondes).

