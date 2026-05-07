from google.cloud import datastore

client = datastore.Client()

KINDS = ["User", "Post", "Follow"]

for kind in KINDS:
    print(f"Processing {kind}")

    query = client.query(kind=kind)
    query.keys_only = True

    while True:
        entities = list(query.fetch(limit=500))

        if not entities:
            break

        keys = [e.key for e in entities]
        client.delete_multi(keys)

        print(f"Deleted {len(keys)} from {kind}")