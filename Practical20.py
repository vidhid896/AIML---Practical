burglary = 0.01
earthquake = 0.02

alarm = 0.95 * burglary + 0.30 * earthquake

print("Burglary:", burglary)
print("Earthquake:", earthquake)
print("Alarm Probability:", round(alarm, 4))
