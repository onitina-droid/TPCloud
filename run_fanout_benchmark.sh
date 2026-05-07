#!/bin/bash
VERSION="20260505t140252"                    # À adapter – votre version active
SERVICE="default"
HOST="https://myprojectcloud-489814.ew.r.appspot.com"
RESULTS_DIR="results"
mkdir -p $RESULTS_DIR

monitor_instances() {
    local max=0
    local end=$(( $(date +%s) + 30 ))
    while [ $(date +%s) -lt $end ]; do
        count=$(gcloud app instances list --version=$VERSION --service=$SERVICE --format="value(id)" 2>/dev/null | wc -l)
        [ $count -gt $max ] && max=$count
        sleep 2
    done
    echo $max
}

for FOLLOWEES in 20 40 60; do
    echo "============================================"
    echo "Mise à jour des follows à $FOLLOWEES par utilisateur"
    python update_follows.py $FOLLOWEES
    sleep 3

    for RUN in 1 2 3; do
        echo "=== Test fanout $FOLLOWEES followees, run $RUN ==="
        # Supprimer toutes les instances de la version
        gcloud app instances list --format="value(id)" --version=$VERSION --service=$SERVICE | while read id; do
            gcloud app instances delete $id --quiet
        done
        sleep 2

        locust -f locustfile.py --headless -u 50 -r 5 --run-time 30s --host=$HOST --csv=$RESULTS_DIR/fanout_test_${FOLLOWEES}_run${RUN} &
        LOCUST_PID=$!
        MAX_INSTANCES=$(monitor_instances)
        wait $LOCUST_PID
        echo $MAX_INSTANCES > $RESULTS_DIR/instances_fanout_${FOLLOWEES}_run${RUN}.txt
        echo "=== Terminé: instances max = $MAX_INSTANCES ==="
    done
done

echo "Tous les tests fanout terminés."
