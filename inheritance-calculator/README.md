# Inheritance Calculator

You add the relatives someone leaves behind around a woven star. The star divides into their shares while you add them, and the list beside it says what each one receives and why.

- All heirs and limits of the original, the amounts for wealth, zakat, mehr, loan and will, and a will of at most one third
- Exact fractions, percentages, amounts, and the amount for each person of a group
- Shares that were increased or reduced, before and after
- The result as a PDF

It is an aid for calculating. For a real case, please ask a scholar.

## Start it

`Inheritance Calculator.exe`, or from here:

```powershell
python app.py
```

It needs Python (made with 3.14) and nothing else. The window is the WebView2 that belongs to Windows 11.

## Where things are

| | |
|---|---|
| `inheritance/rules.py` | the rules, taken over from `Inheritance.py` |
| `inheritance/estate.py` | wealth, debts, the will, and what is left to divide |
| `inheritance/words.py` | the sentences that explain a share |
| `ui/` | the page: the star, the list, the sheet for the PDF |
| `tests/` | tests, and the comparison with the original |

## Tests

```powershell
python -m pytest tests
```

`tests/compare.py` runs the original `Inheritance.py` and the new rules for every small family and for thousands of random larger ones, and compares each share. It finds the original in `november-2021`, or where `INHERITANCE_ORIGINAL` says. `tests/original-results.json` keeps the results of the original, so the tests also work without it.
