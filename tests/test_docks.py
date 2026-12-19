from app import app
from docks import stations


def test_a_station_is_found_by_its_id(tmp_path):
    file = tmp_path / "stations.csv"
    file.write_text("id,name,docks\npark,North Park,12\n")
    assert stations(file) == {"park": {"name": "North Park", "docks": 12}}


def test_the_service_lists_our_stations():
    assert app.test_client().get("/stations").json == stations()


def test_a_station_we_do_not_have():
    assert app.test_client().get("/stations/nowhere").status_code == 404
