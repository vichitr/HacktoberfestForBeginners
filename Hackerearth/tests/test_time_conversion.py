# ...new file...
from Hackerearth.time_conversion import timeConversion

def test_pm_example():
    assert timeConversion("07:05:45PM") == "19:05:45"

def test_am_midnight():
    assert timeConversion("12:00:00AM") == "00:00:00"

def test_noon():
    assert timeConversion("12:00:00PM") == "12:00:00"

def test_am_normal():
    assert timeConversion("01:15:30AM") == "01:15:30"
# ...new file...