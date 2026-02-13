from src.main import build_average_gdp


def test_average_gdp_basic_mean():
    rows = [
        {"country": "A", "gdp": "10"},
        {"country": "A", "gdp": "30"},
        {"country": "B", "gdp": "20"},
    ]

    got = build_average_gdp(rows)
    got_dict = dict(got)

    assert got_dict["A"] == 20.00
    assert got_dict["B"] == 20.00


def test_average_gdp_sorted_desc():
    rows = [
        {"country": "A", "gdp": "10"},
        {"country": "B", "gdp": "100"},
        {"country": "A", "gdp": "20"},
    ]

    got = build_average_gdp(rows)

    assert got[0][0] == "B"
    assert got[0][1] == 100.00

    assert got[1][0] == "A"
    assert got[1][1] == 15.00
