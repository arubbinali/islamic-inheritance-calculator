"""Holds the new calculation against the original, family by family.

    python tests/compare.py            every small family, and thousands of random ones
    python tests/compare.py --keep N   writes N families and what the original says to original-results.json
"""
import json
import os
import random
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
from inheritance import Estate, divide  # noqa: E402
from original import Original  # noqa: E402

SPOUSES = [{}, {"husband": 1}] + [{"wives": n} for n in range(1, 5)]
EVEN = 24 * 5 * 7 * 9 * 11 * 13 * 1000   # divides without a remainder, so that rounding cannot matter


def every_family():
    for spouse, (f, m, gf, pg, mg), s, d, b, si, gs, gd in product(SPOUSES, product((0, 1), repeat=5), range(3), range(4), range(3), range(3), range(3), range(3)):
        yield {**spouse, "father": f, "mother": m, "paternal_grandfather": gf, "paternal_grandmother": pg, "maternal_grandmother": mg, "sons": s, "daughters": d, "brothers": b, "sisters": si, "grandsons": gs, "granddaughters": gd}


def random_family(pick):
    family = dict(pick.choice(SPOUSES))
    for who in ("father", "mother", "paternal_grandfather", "paternal_grandmother", "maternal_grandmother"):
        family[who] = pick.random() < 0.45
        family[who] = int(family[who])
    for who in ("sons", "daughters", "brothers", "sisters", "grandsons", "granddaughters"):
        family[who] = pick.choice((0, 0, 0, 1, 1, 2, 3, 4, 7, 12))
    return family


def random_estate(pick):
    wealth = pick.choice((pick.randint(1, 900), pick.randint(1000, 90000), pick.randint(100000, 90000000)))
    debts = [pick.choice((0, 0, pick.randint(0, wealth // 4))) for _ in range(3)]
    return [wealth, *debts, pick.choice((0, 0, pick.randint(0, wealth)))]


def held_against(run, family, money, close):
    """Empty when both agree. `close` is how far amounts may lie apart, in units of money."""
    old, new, estate = run(family, *money), divide(family), Estate(*money)
    found = []
    if abs(old["amount"] - float(estate.divided)) > 1e-6 * max(1, old["amount"]):
        found.append(f"divided: {old['amount']} / {float(estate.divided)}")
    for who, was in old["shares"].items():
        now = float(new.shares[who].share * estate.divided) if who in new.shares else 0.0
        if abs(was - now) > close + 1e-9 * max(1, old["amount"]):
            found.append(f"{who}: {was} / {now}")
    return found, old["crashes"], new.total


def part(job):
    kind, number, of = job
    run, out, seen, crashes, odd = Original(), [], 0, 0, {"less": 0, "more": 0}
    if kind == "every":
        for i, family in enumerate(every_family()):
            if i % of != number or not any(family.values()):
                continue
            found, crash, total = held_against(run, family, [EVEN], 0)
            seen += 1; crashes += crash; odd["less"] += total < 1; odd["more"] += total > 1
            if found: out.append((family, found))
    else:
        pick = random.Random(number)
        for _ in range(2500):
            family, money = random_family(pick), random_estate(pick)
            if not any(family.values()) or money[0] - sum(money[1:4]) <= 0:
                continue
            # The original rounds what is left over to whole units, so that is as far as they may be apart.
            found, crash, total = held_against(run, family, money, 0.5)
            seen += 1; crashes += crash
            if found: out.append((family, money, found))
    return kind, seen, out, crashes, odd


def keep(count):
    pick, run, out = random.Random(2026), Original(), []
    families = [one for one in every_family() if any(one.values())]
    for family in pick.sample(families, count // 2) + [random_family(pick) for _ in range(count - count // 2)]:
        money = random_estate(pick)
        if any(family.values()) and money[0] - sum(money[1:4]) > 0:
            old = run(family, *money)
            out.append({"family": {k: v for k, v in family.items() if v}, "money": money, "divided": old["amount"], "shares": {k: v for k, v in old["shares"].items() if v}})
    (HERE / "original-results.json").write_text("[\n" + ",\n".join(json.dumps(one) for one in out) + "\n]\n", encoding="utf-8")
    print(f"{len(out)} families kept")


if __name__ == "__main__":
    if "--keep" in sys.argv:
        keep(int(sys.argv[sys.argv.index("--keep") + 1])); sys.exit()
    start, many = time.time(), max(2, (os.cpu_count() or 4) - 4)
    jobs = [("every", i, 24) for i in range(24)] + [("random", 100 + i, 0) for i in range(24)]
    with ProcessPoolExecutor(many) as pool:
        results = list(pool.map(part, jobs))
    bad = 0
    for kind, text in (("every", "small families, every one"), ("random", "random families and amounts")):
        mine = [one for one in results if one[0] == kind]
        wrong = [w for one in mine for w in one[2]]; bad += len(wrong)
        print(f"{sum(one[1] for one in mine):>8,} {text}: {len(wrong)} differ")
        for one in wrong[:5]: print("   ", *one)
        if kind == "every":
            print(f"         of these, {sum(one[4]['less'] for one in mine):,} leave a part without an heir, {sum(one[4]['more'] for one in mine):,} give away more than there is, and the table of the original would stop at {sum(one[3] for one in mine):,}")
    print(f"{time.time() - start:.0f} s")
    sys.exit(bool(bad))
