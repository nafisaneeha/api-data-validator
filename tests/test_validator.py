from validator import validate_users


def test_validate_users():
    mock_data = [
        {"id": 1, "name": "Test User", "email": "test@example.com"},
        {"id": 2, "name": "Bad User", "email": "invalidemail"}
    ]

    result = validate_users(mock_data)

    assert len(result) == 1
    assert result[0]["email"] == "test@example.com"