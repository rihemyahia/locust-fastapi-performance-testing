
from locust import HttpUser, task, between


class FastAPIUser(HttpUser):

    # Wait between 1 and 3 seconds between requests
    wait_time = between(1, 3)

    @task(3)
    def home(self):
        self.client.get("/")

    @task(2)
    def addition(self):
        self.client.get("/addition?a=10&b=5")

    @task(2)
    def soustraction(self):
        self.client.get("/soustraction?a=10&b=5")

    @task(2)
    def greeting(self):
        self.client.get("/greeting?name=Rihem")

    @task(2)
    def multiply(self):
        self.client.post(
            "/multiply",
            json={"a": 10, "b": 5}
        )

    @task(2)
    def divide(self):
        self.client.post(
            "/divide",
            json={"a": 10, "b": 2}
        )

    @task(1)
    def remove_item(self):
        self.client.delete("/remove/1")

    @task(1)
    def update_item(self):
        self.client.put(
            "/update/1",
            json={"name": "updated_item", "value": 50}
        )
