# Islamic Inheritance Calculator

A desktop app for Windows that divides an estate between heirs under Islamic inheritance rules, while you build the family in a picture.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/shares-light.webp">
  <img src="docs/shares-dark.webp" alt="A star pattern divided into the shares of a wife, a mother, two sons and a daughter, with the amounts beside it">
</picture>

**[Download it for Windows](https://github.com/arubbinali/islamic-inheritance-calculator/releases/latest/download/Inheritance-Calculator.exe)**, [try it in your browser](https://doaor.com/demos/inheritance-calculator/), or [see it on doaor.com](https://doaor.com/works/projects.html#inheritance).

This is the version of December 2026, built again from the beginning, with the same rules as the first one. That one is still here, in [`november-2021`](november-2021). I wrote it in Grade 9, and it placed second at my school's science and art exhibition in November 2021.

## What it does

- Covers 13 kinds of relative: spouses, parents, children, grandchildren, siblings and grandparents. Relatives who cannot be combined cannot be chosen, and it says why.
- Subtracts unpaid zakat, mehr, loans and the will before dividing the estate, and caps the will at one third.
- Gives every share as an exact fraction, a percentage and an amount, with the reason for it. Also when somebody receives nothing.
- Shows *awl* (shares that add up to more than the estate) and *radd* (shares that add up to less) before and after.
- Saves the result as a PDF.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/reduced-light.webp">
  <img src="docs/reduced-dark.webp" alt="The shares of a husband, both parents and two daughters, reduced because together they are more than the estate">
</picture>

## Start it

Download [`Inheritance-Calculator.exe`](https://github.com/arubbinali/islamic-inheritance-calculator/releases/latest/download/Inheritance-Calculator.exe) and open it. Nothing has to be installed. It needs Windows 11, or Windows 10 with Microsoft's [WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/).

The file is not signed, so Windows may ask before it opens it for the first time: **More info**, then **Run anyway**.

To start it from the source you need Windows and Python 3.12 or newer, and nothing else:

```powershell
git clone https://github.com/arubbinali/islamic-inheritance-calculator.git
cd islamic-inheritance-calculator
python inheritance-calculator/app.py
```

## Example

A man leaves a wife, both parents, two daughters and a son. His estate is 120,000, with 2,000 zakat, a 5,000 loan and a 10,000 will, so 103,000 is divided:

| Heir | Share | Amount |
| --- | --- | ---: |
| Wife | 1/8 | 12,875.00 |
| Father | 1/6 | 17,166.67 |
| Mother | 1/6 | 17,166.67 |
| Each daughter | 13/96 | 13,947.92 |
| Son | 13/48 | 27,895.83 |

## Project structure

```text
islamic-inheritance-calculator/
├── inheritance-calculator/    The app
│   ├── app.py                 Start here
│   ├── inheritance/           The rules, in Python
│   ├── ui/                    The page, in JavaScript and CSS
│   └── tests/
├── shared/                    The window, the look and the dust
└── november-2021/             The first version
```

`shared` is the same in [Query Visualizer](https://github.com/arubbinali/query-visualizer) and [MathLab GUI](https://github.com/arubbinali/mathlab-gui).

## Tests

```powershell
python -m pip install pytest
python -m pytest inheritance-calculator shared
```

The rules are those of the first version. This runs both for 246,623 families and compares every share:

```powershell
python inheritance-calculator/tests/compare.py
```

## Make the .exe

```powershell
python -m pip install pyinstaller
python shared/build.py inheritance-calculator
```

## Please note

This is an aid for calculating, not a religious or legal ruling. Schools of thought differ on some cases, so check real estates with a qualified scholar.

## License

[MIT](LICENSE). The letters are [Montserrat](https://github.com/JulietaUla/Montserrat), under the SIL Open Font License.
