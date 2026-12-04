# wifi-dead-zone-mapper

Find Wi-Fi dead zones from a signal survey CSV: rooms whose worst reading is -80 dBm or weaker.

Sample input is included (sample-survey.csv).

## How to run

```sh
python3 main.py sample-survey.csv
```

## Example output

```
Wi-Fi dead-zone survey: 10 readings across 5 rooms
Server Room: worst -91 dBm, 2 of 2 readings below -75 dBm - DEAD ZONE
Store Room: worst -84 dBm, 2 of 2 readings below -75 dBm - DEAD ZONE
Reception: worst -82 dBm, 1 of 2 readings below -75 dBm - DEAD ZONE
Meeting Room A: worst -79 dBm, 1 of 2 readings below -75 dBm - WEAK
Office North: worst -66 dBm, 0 of 2 readings below -75 dBm - OK
3 of 5 rooms are dead zones.
```

Standard library only. Run the tests with `python3 -m unittest discover`.
