rules = {
    "Fever": 0.8,
    "Cough": 0.7,
    "Headache": 0.6
}

score = 0
for symptom, value in rules.items():
    if input(f"Do you have {symptom}? yes/no: ").lower() == "yes":
        score += value

print("Confidence:", round(score / 2.1 * 100, 2), "%")
