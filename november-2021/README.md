# Islamic Inheritance Calculator, November 2021

This is the first version, from November 2021. [The new version](../README.md) is on the front page of this repository.

A terminal program that divides an estate between heirs under Islamic inheritance rules, then shows each share as text, a tree, a table and a pie chart.

I wrote it in Grade 9. It placed second at my school's science and art exhibition in November 2021.

![Inheritance table in the terminal](docs/screenshot.jpg)

## What it does

- Covers 13 kinds of relative: spouses, parents, children, grandchildren, siblings and grandparents.
- Subtracts unpaid zakat, mehr, loans and the will before dividing the estate, and caps the will at one third.
- Handles *awl* (shares that add up to more than the estate) and *radd* (shares that add up to less).
- Checks each answer, for example rejecting a surviving husband and wife together.

## Run it

You need Python 3.10+.

```powershell
git clone https://github.com/arubbinali/islamic-inheritance-calculator.git
cd islamic-inheritance-calculator/november-2021
python -m pip install -r requirements.txt
python launcher.py
```

## Example

A man leaves a wife, both parents, two daughters and a son. His estate is 120,000, with 2,000 zakat, a 5,000 loan and a 10,000 will, so 103,000 is divided:

| Heir | Share | Amount |
| --- | --- | ---: |
| Wife | 1/8 | 12,875.00 |
| Father | 1/6 | 17,166.67 |
| Mother | 1/6 | 17,166.67 |
| Each daughter | Half of a son's share | 13,947.92 |
| Son | Remainder, 2:1 with daughters | 27,895.83 |

## Tests

```powershell
python -m pip install pytest
python -m pytest
```

The test runs the whole program, animations included, so it takes about 40 seconds.

## Please note

This is a school project, not a religious or legal ruling. Schools of thought differ on some cases, so check real estates with a qualified scholar.

## License

[MIT](../LICENSE)
