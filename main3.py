import time
import datetime

now = datetime.datetime.now()

print("Current date and time:", now)
print("Current year:", now.year)
print("Month of year:", now.strftime("%B"))
print("Week number of the year:", time.strftime("%W"))
print("Weekday of the week:", now.isoweekday())
print("Day of year:", now.strftime("%j"))
print("Day of the month:", now.day)
print("Day of week:", now.strftime("%A"))
