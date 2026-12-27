"""The calculation of the Inheritance Calculator, without anything to look at."""
from .estate import Estate, amount
from .rules import LIMITS, PEOPLE, Division, Share, divide

__all__ = ["Division", "Estate", "LIMITS", "PEOPLE", "Share", "amount", "divide"]
