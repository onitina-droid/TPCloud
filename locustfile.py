from locust import HttpUser, task, between
import random

class TinyInstaUser(HttpUser):
    wait_time = between(0.5, 2)

    @task
    def get_timeline(self):
        user_id = random.randint(1, 1000)
        self.client.get(f"/api/timeline?user=user_{user_id}", name="/api/timeline")