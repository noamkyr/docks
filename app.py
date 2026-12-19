"""The docks service: GET /stations and GET /stations/<id>"""

from flask import Flask

from docks import stations

app = Flask(__name__)


@app.get("/stations")
def get_stations():
    return stations()


@app.get("/stations/<station>")
def get_station(station: str):
    found = stations().get(station)
    return found or ({"error": "no such station"}, 404)
