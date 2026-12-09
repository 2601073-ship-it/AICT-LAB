# Task 5: Electricity Bill

consumer_name = "Zainab Raza"
meter_number = "MTR-883920"
units_consumed = 215
rate_per_unit = 10

bill_amount = units_consumed * rate_per_unit

print("=== Electricity Bill ===")
print(f"Consumer Name  : {consumer_name}")
print(f"Meter Number   : {meter_number}")
print(f"Units Consumed : {units_consumed}")
print(f"Rate per Unit  : Rs. {rate_per_unit}")
print(f"Total Bill     : Rs. {bill_amount:,}")
