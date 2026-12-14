"""The regression test of defect C: it fails on the defect and passes on the fix."""

from datetime import date

from readcheck.anomalies import Anomaly
from readcheck.readings import Meter
from readcheck.report import anomalies_by_district

METERS = {"M-0001": Meter("M-0001", "D-05", "residential"),
          "M-0002": Meter("M-0002", "D-06", "residential")}


def test_defect_c_an_anomaly_is_listed_in_its_own_district_only():
    anomaly = Anomaly("M-0001", date(2026, 9, 1), 9.0, 1.0)
    groups = anomalies_by_district([anomaly], METERS)
    assert groups == {"D-05": [anomaly], "D-06": []}
    assert groups["D-05"] is not groups["D-06"]
