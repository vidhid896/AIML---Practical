import math

X = [[1,20],[2,21],[3,22],[8,30],[9,31],[10,32]]
y = ["No","No","No","Yes","Yes","Yes"]

a = float(input("Enter value 1: "))
b = float(input("Enter value 2: "))

scores = {}

for c in ["No","Yes"]:
    rows = [X[i] for i in range(len(y)) if y[i] == c]
    p = len(rows)/len(y)

    for j, v in enumerate([a,b]):
        m = sum(r[j] for r in rows)/len(rows)
        s = sum((r[j]-m)**2 for r in rows)/len(rows)
        s = max(s, 1e-9)
        p *= math.exp(-(v-m)**2/(2*s))/math.sqrt(2*math.pi*s)

    scores[c] = p

print("Prediction:", max(scores, key=scores.get))
