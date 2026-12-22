actual = [1, 1, 0, 0, 1]
predicted = [1, 0, 0, 0, 1]

tp = sum(a == 1 and p == 1 for a, p in zip(actual, predicted))
tn = sum(a == 0 and p == 0 for a, p in zip(actual, predicted))
fp = sum(a == 0 and p == 1 for a, p in zip(actual, predicted))
fn = sum(a == 1 and p == 0 for a, p in zip(actual, predicted))

print("Confusion Matrix:")
print([[tn, fp], [fn, tp]])
print("Accuracy:", (tp + tn) / len(actual) * 100, "%")
