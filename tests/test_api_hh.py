import pytest
from unittest.mock import patch, MagicMock
from src.api_hh import HeadHunterAPI


def test_connect_success():
    api = HeadHunterAPI()

    with patch("requests.get") as mock_get:
        mock_response = MagicMock()
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        api._connect()

        mock_get.assert_called_once_with("https://api.hh.ru/vacancies")
        mock_response.raise_for_status.assert_called_once()


def test_connect_failure():
    api = HeadHunterAPI()

    with patch("requests.get") as mock_get:
        mock_response = MagicMock()
        mock_response.raise_for_status.side_effect = Exception("Ошибка подключения")
        mock_get.return_value = mock_response

        with pytest.raises(Exception, match="Ошибка подключения"):
            api._connect()


def test_get_vacancies_success():
    api = HeadHunterAPI()

    fake_items = [
        {"name": "Python Developer", "salary": {"from": 100000, "to": 150000}, "alternate_url": "https://example.com"}
    ]

    with patch("requests.get") as mock_get:
        # Первый вызов — в _connect()
        mock_response_connect = MagicMock()
        mock_response_connect.raise_for_status.return_value = None

        # Второй вызов — в get_vacancies()
        mock_response_data = MagicMock()
        mock_response_data.raise_for_status.return_value = None
        mock_response_data.json.return_value = {"items": fake_items}

        mock_get.side_effect = [mock_response_connect, mock_response_data]

        result = api.get_vacancies("python")

        assert result == fake_items
        assert len(result) == 1
        assert result[0]["name"] == "Python Developer"

        mock_get.assert_any_call("https://api.hh.ru/vacancies")  # из _connect
        mock_get.assert_any_call("https://api.hh.ru/vacancies", params={"text": "python", "area": 1, "per_page": 20})


def test_get_vacancies_empty():
    api = HeadHunterAPI()

    with patch("requests.get") as mock_get:
        mock_response_connect = MagicMock()
        mock_response_connect.raise_for_status.return_value = None

        mock_response_data = MagicMock()
        mock_response_data.raise_for_status.return_value = None
        mock_response_data.json.return_value = {}  # нет "items"

        mock_get.side_effect = [mock_response_connect, mock_response_data]

        result = api.get_vacancies("java")
        assert result == []
