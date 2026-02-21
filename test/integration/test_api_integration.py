import json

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

    def test_echo(self):
        response = client.post(
            "/echo/1234",
            data=json.dumps(
                {"title": "some title", "timestamp": "2026-02-19T00:04:58.974Z", "description": "some details"}
            ),
            headers={"h1": "h1_value", "content-type": "application/json"},
        )
        assert response.status_code == 200
        assert response.json() == {
            "data": {"description": "some details", "timestamp": "2026-02-19T00:04:58.974000Z", "title": "some title"},
            "id": 1234,
            "name": "Simple Calculator",
            "request": {
                "body": '{"title": "some title", "timestamp": "2026-02-19T00:04:58.974Z", '
                '"description": "some details"}',
                "headers": {
                    "accept": "*/*",
                    "accept-encoding": "gzip, deflate",
                    "connection": "keep-alive",
                    "content-length": "95",
                    "content-type": "application/json",
                    "h1": "h1_value",
                    "host": "testserver",
                    "user-agent": "testclient",
                },
                "method": "POST",
                "path_params": {"id": "1234"},
                "query_params": {},
                "url": "http://testserver/echo/1234",
            },
        }

    def test_health_ready_check(self):
        response = client.get("/health/ready")
        assert response.status_code == 200
        assert response.json() == {"status": "ready"}

    def test_health_live_check(self):
        response = client.get("/health/live")
        assert response.status_code == 200
        assert response.json() == {"status": "alive"}
