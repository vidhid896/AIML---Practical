data = [10, 20, 30, 40, 50]

minimum = min(data)
maximum = max(data)
mean = sum(data) / len(data)
std = (sum((x-mean)**2 for x in data)/len(data))**0.5

print("Min-Max Scaling:")
print([round((x-minimum)/(maximum-minimum), 2) for x in data])

print("Standardization:")
print([round((x-mean)/std, 2) for x in data])
