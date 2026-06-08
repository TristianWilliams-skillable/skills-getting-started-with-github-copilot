def test_get_activities_returns_expected_structure(client):
    response = client.get("/activities")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert len(data) == 9

    required_fields = {"description", "schedule", "max_participants", "participants"}
    for activity_name, activity_data in data.items():
        assert required_fields.issubset(activity_data.keys())
        assert isinstance(activity_name, str)
        assert isinstance(activity_data["description"], str)
        assert isinstance(activity_data["schedule"], str)
        assert isinstance(activity_data["max_participants"], int)
        assert isinstance(activity_data["participants"], list)
