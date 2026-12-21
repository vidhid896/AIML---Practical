# Bayes' Theorem

total = 1000
sick = 100
healthy = 900

positive_sick = 90
positive_healthy = 45

# Prior Probability
prior = sick / total

# Conditional Probability
conditional = positive_sick / sick

# Probability of Positive Test in Healthy People
healthy_conditional = positive_healthy / healthy

# Evidence using Total Probability Formula
evidence = (conditional * prior) + (healthy_conditional * (healthy / total))

# Posterior Probability
posterior = (conditional * prior) / evidence

print("Prior Probability:", prior)
print("Conditional Probability:", conditional)
print("Evidence:", evidence)
print("Posterior Probability:", posterior)

=============================================================================
ex 20 alarm
# Given probabilities
call1 = 0.90
call2 = 0.70
alarm = 0.001
no_burglary = 0.999
no_earthquake = 0.998

# BBN formula
result = call1 * call2 * alarm * no_burglary * no_earthquake

# Display result
print("Joint Probability =", result)
print("Percentage =", result * 100, "%")
