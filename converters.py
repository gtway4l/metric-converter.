# --- Contents of converters.py ---
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def km_to_miles(km):
    return km * 0.621371

def kg_to_pounds(kg):
    return kg * 2.20462

EARTH_RADIUS_KM = 6371

# --- In main.py you would write: import converters ---
# Using the functions:
print(celsius_to_fahrenheit(100))   # 212.0
print(km_to_miles(10))              # 6.21371
print(kg_to_pounds(70))             # 154.32
print(EARTH_RADIUS_KM)              # 6371