import datetime

# Šiandienos data ir laikas kartu
print(datetime.datetime.now())

# Tik data
print(datetime.date.today())

# Tik laikas
print(datetime.datetime.now().time())

from datetime import date

print(date.today())

from datetime import date as data

print(data.today())