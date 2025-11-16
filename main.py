import os
from datetime import date
import holidays

country = input("What is your country code? (Reference https://holidays.readthedocs.io/en/latest/#available-countries): ").upper().strip()
year = int(input("Enter the year you want the holidays of F.E 2025: "))
data = holidays.CountryHoliday(country, years=year)

for date, name in sorted(data.items()):
    print(date, name)
