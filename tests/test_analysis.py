from app.services.analysis import POTENTIAL_ISSUES, SKIN_TYPES, mock_analysis


def test_mock_analysis_returns_expected_keys():
    result = mock_analysis("abc123", {})
    assert result["image_id"] == "abc123"
    assert result["skin_type"] in SKIN_TYPES
    assert isinstance(result["confidence"], float)
    assert isinstance(result["issues"], list)
    assert all(issue in POTENTIAL_ISSUES or issue == "None detected" for issue in result["issues"])
