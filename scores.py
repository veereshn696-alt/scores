import sys
scores = []
if len(sys.argv) > 1:
    scores = list(map(int, sys.argv[1:]))
if not scores:
    print("No valid scores provided, using default.")
    scores = [70, 80, 90]
total = sum(scores)
average = total / len(scores)
maximum = max(scores)
minimum = min(scores)

print("Scores:", scores)
print("Total score:", total)
print("Average score:", average)
print("Maximum score:", maximum)
print("Minimum score:", minimum)
