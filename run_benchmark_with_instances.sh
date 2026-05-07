#!/bin/bash
VERSION="20260505t140252"      # Remplacez par votre version actuelle (celle avec TRAFFIC_SPLIT=1.00)
SERVICE="default"
HOST="https://myprojectcloud-489814.ew.r.appspot.com"   # Vérifiez la région (ew ou uc)
RESULTS_DIR="results"
mkdir -p $RESULTS_DIR

# Fonction qui surveille les instances pendant 30 secondes et retourne le maximum
monitor_instances() {
    local max=0
    local end=$(( $(date +%s) + 30 ))   # durée = 30 secondes
    while [ $(date +%s) -lt $end ]; do
        count=$(gcloud app instances list --version=$VERSION --service=$SERVICE --format="value(id)" 2>/dev/null | wc -l)
        [ $count -gt $max ] && max=$count
        sleep 2
    done
    echo $max
}

for USERS in 1 10 20 50 100 1000; do
    # Ajuster le taux d'arrivée pour éviter des démarrages trop longs
    if [ $USERS -eq 1 ]; then RATE=1
    elif [ $USERS -le 20 ]; then RATE=2
    elif [ $USERS -le 100 ]; then RATE=10
    else RATE=50
    fi

    for RUN in 1 2 3; do
        echo "=== Test $USERS users, run $RUN (rate $RATE) ==="
        
        # Supprimer toutes les instances de la version
        gcloud app instances list --format="value(id)" --version=$VERSION --service=$SERVICE | while read id; do
            gcloud app instances delete $id --quiet
        done
        sleep 2
        
        # Lancer Locust en arrière-plan
        locust -f locustfile.py --headless -u $USERS -r $RATE --run-time 30s --host=$HOST --csv=$RESULTS_DIR/conc_test_${USERS}_run${RUN} &
        LOCUST_PID=$!
        
        # Lancer la surveillance des instances (max pendant le test)
        MAX_INSTANCES=$(monitor_instances)
        
        # Attendre la fin de Locust
        wait $LOCUST_PID
        
        # Sauvegarder le nombre max d'instances
        echo $MAX_INSTANCES > $RESULTS_DIR/instances_${USERS}_run${RUN}.txt
        echo "=== Terminé: instances max = $MAX_INSTANCES ==="
    done
done

echo "Tous les tests terminés."
