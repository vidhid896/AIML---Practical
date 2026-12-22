sunny = 0.6
rainy = 0.4

temperature = input("Temperature (hot/cold): ").lower()
humidity = input("Humidity (high/low): ").lower()

if humidity == "high":
    rainy += 0.3
if temperature == "hot":
    sunny += 0.2

print("Predicted Weather:", "Rainy" if rainy > sunny else "Sunny")
