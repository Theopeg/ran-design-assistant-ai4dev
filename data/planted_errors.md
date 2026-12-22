# Planted errors in stations.json

7 errors in 6 stations, added by hand. All other stations are clean.
Do not run scripts/make_stations.py again: it overwrites them.

| Station | Cell | Field | Correct value | Planted value | Rule |
| --- | --- | --- | --- | --- | --- |
| ST-07 | 3 | band | L2100 | L1800 | allowed_band |
| ST-12 | 2 | tilt | 2 | 15 | tilt_range |
| ST-15 | 2 | azimuth | 180 | 400 | azimuth_range |
| ST-18 | 1 | height | 22 | 45 | height_range |
| ST-18 | 2 | antenna | ANT-ASI | ANT-AAU | antenna_band_match |
| ST-20 | 2 | tilt | 12 | null | no_empty_fields |
| ST-22 | 3 | antenna | ANT-AAU | ANT-ASI | antenna_band_match |