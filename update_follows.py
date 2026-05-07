import sys
import random
from google.cloud import datastore

client = datastore.Client()

def set_follows(target_follows):
    query = client.query(kind='User')
    users = list(query.fetch())
    user_names = [u.key.name for u in users]
    n = len(user_names)
    for user_entity in users:
        others = [u for u in user_names if u != user_entity.key.name]
        if len(others) < target_follows:
            target_follows = len(others)  # sécurité
        follows = random.sample(others, target_follows)
        user_entity['follows'] = follows
        client.put(user_entity)
    print(f"Follows mis à jour à {target_follows} par utilisateur.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python update_follows.py <nb_follows>")
        sys.exit(1)
    set_follows(int(sys.argv[1]))
