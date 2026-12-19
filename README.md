# docks

Where the city's bikes can be taken and left. `GET /stations` lists the stations, and
`GET /stations/harbour` says how many docks one of them has. The stations are in `stations.csv`.

Before a version is built, these three must succeed:

```
ruff check .
pytest
python contract.py
```

`contract.py` asks the city whether it accepts our stations as they are in `stations.csv`. It signs in with
the key in the environment variable `CITY_KEY`.

They need the packages of `requirements.txt` and `requirements-dev.txt`, and Python 3.13.
