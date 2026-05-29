def test_get_activities_returns_all_activities(client):
    # Arrange
    expected_name = "Chess Club"

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    payload = response.json()
    assert isinstance(payload, dict)
    assert expected_name in payload
    assert "participants" in payload[expected_name]
    assert isinstance(payload[expected_name]["participants"], list)
