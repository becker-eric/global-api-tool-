from main import decode_slots, change_timezone, check_holiday, find_slots, format_and_save


def test_decode_slots():
    result = decode_slots("2026-12-03 09:00 - 18:00")
    assert result["date"] == "2026-12-03"
    assert result["start"] == "09:00"
    assert result["end"] == "18:00"


def test_change_timezone_berlin():
    utc = change_timezone("2026-12-03", "14:00", "Europe/Berlin")
    assert utc.hour == 13


def test_change_timezone_chicago():
    utc = change_timezone("2026-12-03", "08:00", "America/Chicago")
    assert utc.hour == 14


def test_check_holiday_found():
    holidays = [{"date": "2026-01-01", "name": "New Year's Day"}]
    is_holiday, name = check_holiday("2026-01-01", holidays)
    assert is_holiday == True
    assert name == "New Year's Day"


def test_check_holiday_not_found():
    holidays = [{"date": "2026-01-01", "name": "New Year's Day"}]
    is_holiday, name = check_holiday("2026-01-02", holidays)
    assert is_holiday == False


def test_find_slots_friday():
    result = find_slots("2026-12-04", [], [], [], "Europe/Berlin", "America/Chicago")
    assert result is None


def test_find_slots_overlap():
    own = [{"date": "2026-12-03", "start": "14:00", "end": "18:00"}]
    other = [{"date": "2026-12-03", "start": "08:00", "end": "12:00"}]
    result = find_slots("2026-12-03", own, other, [], "Europe/Berlin", "America/Chicago")
    assert len(result) == 1


def test_find_slots_no_overlap():
    own = [{"date": "2026-12-03", "start": "09:00", "end": "10:00"}]
    other = [{"date": "2026-12-03", "start": "11:00", "end": "12:00"}]
    result = find_slots("2026-12-03", own, other, [], "Europe/Berlin", "America/Chicago")
    assert len(result) == 0


def test_format_and_save_empty():
    format_and_save([], "Europe/Berlin", "America/Chicago", "test_empty.txt")
    file = open("test_empty.txt", "r")
    text = file.read()
    file.close()
    assert "No overlapping meeting slots found." in text


def test_format_and_save_weekend():
    format_and_save(None, "Europe/Berlin", "America/Chicago", "test_weekend.txt")
    file = open("test_weekend.txt", "r")
    text = file.read()
    file.close()
    assert "Try again next week" in text


def run_all_tests():
    test_decode_slots()
    test_change_timezone_berlin()
    test_change_timezone_chicago()
    test_check_holiday_found()
    test_check_holiday_not_found()
    test_find_slots_friday()
    test_find_slots_overlap()
    test_find_slots_no_overlap()
    test_format_and_save_empty()
    test_format_and_save_weekend()
    print("All tests passed.")


if __name__ == "__main__":
    run_all_tests()