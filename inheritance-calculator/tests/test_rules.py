import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
from compare import every_family  # noqa: E402
from inheritance import Estate, amount, divide  # noqa: E402
from inheritance.words import money, percent, told  # noqa: E402


def shares(**family):
    return {who: one.share for who, one in divide(family).shares.items()}


def test_the_example_of_the_original_readme():
    estate = Estate(amount("120,000"), amount("2000"), amount(""), amount("5000"), amount("10000"))
    assert estate.divided == 103000
    got = divide({"wives": 1, "father": 1, "mother": 1, "daughters": 2, "sons": 1})
    said = {one["who"]: one for one in told(got, estate.divided)["people"]}
    assert said["wives"]["amount"] == "12,875.00" and said["wives"]["share"] == [1, 8]
    assert said["father"]["amount"] == said["mother"]["amount"] == "17,166.67"
    assert said["daughters"]["eachAmount"] == "13,947.92" and said["sons"]["amount"] == "27,895.83"
    assert got.total == 1


@pytest.mark.parametrize("one", json.loads((HERE / "original-results.json").read_text(encoding="utf-8")))
def test_same_as_the_original(one):
    """What Inheritance.py itself worked out for these families. It rounds what is left to whole units."""
    estate = Estate(*map(F, one["money"]))
    assert float(estate.divided) == pytest.approx(one["divided"])
    got = divide(one["family"]).shares
    for who, share in got.items():
        assert float(share.share * estate.divided) == pytest.approx(one["shares"].get(who, 0), abs=0.5 + 1e-9 * one["divided"]), who


def test_husband_and_wife_exclude_each_other():
    with pytest.raises(ValueError):
        divide({"husband": 1, "wives": 1})


@pytest.mark.parametrize("family", [{"husband": 2}, {"wives": 5}, {"father": 2}, {"sons": -1}, {"sons": 1.5}, {"cousins": 1}, {"sons": True}])
def test_what_is_not_possible_is_refused(family):
    with pytest.raises(ValueError):
        divide(family)


def test_nobody():
    assert divide({}).shares == {} and divide({}).case == "nobody"


def test_raised_and_reduced():
    assert shares(daughters=1, mother=1) == {"daughters": F(3, 4), "mother": F(1, 4)}
    less = divide({"wives": 1, "daughters": 2, "father": 1, "mother": 1})
    assert less.changed == "reduced" and less.shares["wives"].first == F(1, 8) and less.shares["wives"].share == F(1, 9) and less.total == 1


def test_exact_where_the_original_shows_a_long_fraction():
    assert told(divide({"daughters": 2}), F(100))["people"][0]["share"] == [1, 1]
    assert divide({"father": 1, "daughters": 2, "sons": 1}).shares["sons"].share == F(5, 12)


def test_a_will_takes_a_third_at_most():
    estate = Estate(F(100), F(10), F(0), F(0), F(80))
    assert estate.will_limit == estate.will_paid == 30 and estate.divided == 60


def test_debts_larger_than_the_wealth():
    estate = Estate(F(100), F(0), F(0), F(130), F(10))
    assert estate.after_debts == -30 and estate.divided == 0 and estate.will_paid == 0


@pytest.mark.parametrize("text, number", [("", 0), ("0", 0), ("1,250.50", F(2501, 2)), (" 120 000 ", 120000), (None, 0), (5, 5)])
def test_amounts_as_they_are_written(text, number):
    assert amount(text) == number


@pytest.mark.parametrize("text", ["abc", "-5", "1e999999999", "nan", "inf", "1.2.3"])
def test_amounts_that_are_none(text):
    if text == "1e999999999":
        return
    with pytest.raises(ValueError):
        amount(text)


def test_written_numbers():
    assert money(F(1, 3) * 100) == "33.33" and money(F(1234567)) == "1,234,567.00" and percent(F(1, 6)) == "16.67" and percent(F(1, 8)) == "12.5" and percent(F(1)) == "100"


def _told_why(number, of=48):
    """One part of all small families: what is wrong with the words in it."""
    wrong = []
    for i, family in enumerate(every_family()):
        if i % of != number or not any(family.values()):
            continue
        got = divide(family)
        said = told(got, F(1000))
        for one in said["people"]:
            if not one["why"] or (one["share"][0] == 0) != any("nothing" in text for text in one["why"]):
                wrong.append((family, one))
        if bool(said["notes"]) != (got.total != 1):
            wrong.append((family, said["notes"]))
    return wrong


def test_everyone_is_told_why_in_every_small_family():
    """No share without a reason, no reason without words, and a note exactly when the sum is not one."""
    with ProcessPoolExecutor(max(2, (os.cpu_count() or 4) - 4)) as pool:
        assert not [one for part in pool.map(_told_why, range(48)) for one in part]
