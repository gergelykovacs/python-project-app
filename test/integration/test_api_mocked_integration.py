from unittest.mock import MagicMock

from fastapi.testclient import TestClient

from my_app.main import app, get_calculator

client = TestClient(app)


class TestApiMockedIntegration:
    def test_add_with_dependency_override(self):
        # 1. Create a mock object
        mock_calc = MagicMock()
        mock_calc.add.return_value = 888

        # 2. Override the dependency map
        app.dependency_overrides[get_calculator] = lambda: mock_calc

        # 3. Run Test
        response = client.get("/add", params={"a": 1, "b": 1})
        assert response.json() == {"result": 888}
        assert response.status_code == 200

        # 4. Clean up (reset overrides)
        app.dependency_overrides = {}

    def test_divide_with_dependency_override(self):
        # 1. Create a mock object
        mock_calc = MagicMock()
        mock_calc.divide.side_effect = ValueError("Mocked error")

        # 2. Override the dependency map
        app.dependency_overrides[get_calculator] = lambda: mock_calc

        # 3. Run Test
        response = client.get("/divide", params={"a": 1, "b": 4})
        assert response.json() == {"detail": "Mocked error"}
        assert response.status_code == 400

        # 4. Clean up (reset overrides)
        app.dependency_overrides = {}
