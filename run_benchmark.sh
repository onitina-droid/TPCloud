VERSION="20260505t140252"
SERVICE="default"
HOST="https://myprojectcloud-489814.ew.r.appspot.com"

for USERS in 1 10 20 50 100 1000; do
  for RUN in 1 2 3; do
    echo "=== Test $USERS users, run $RUN ==="
    # Supprimer toutes les instances
    gcloud app instances list --format="value(id)" --version=$VERSION --service=$SERVICE | while read id; do
      gcloud app instances delete $id --quiet
    done
    sleep 2   # laisser le temps de bien supprimer
    # Lancer Locust
    locust -f locustfile.py --headless -u $USERS -r 2 --run-time 30s --host=$HOST --csv=results/conc_test_${USERS}_run${RUN}
    echo "=== Terminé ==="
  done
done
