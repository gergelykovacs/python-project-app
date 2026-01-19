from fastapi.testclient import TestClient

from my_app.main import app  # Import your FastAPI instance

# Initialize the TestClient with your app
client = TestClient(app)


class TestApiIntegration:
    def test_add_endpoint_success(self):
        # Act: Send a GET request to the /add endpoint
        # Query parameters are passed directly in the URL or via params=...
        response = client.get("/add", params={"a": 10, "b": 5})

        # Assert: Check status code and JSON body
        assert response.status_code == 200
        assert response.json() == {"result": 15}

    def test_divide_endpoint_success(self):
        response = client.get("/divide", params={"a": 10, "b": 2})

        assert response.status_code == 200
        assert response.json() == {"result": 5.0}

    def test_divide_by_zero_error(self):
        """
        Test that the application correctly maps the ValueError
        from domain logic to a 400 HTTP Exception.
        """
        response = client.get("/divide", params={"a": 10, "b": 0})

        # Assert
        assert response.status_code == 400

        # Verify the error detail message
        json_data = response.json()
        assert json_data["detail"] == "Cannot divide by zero"

    def test_health_check(self):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}
