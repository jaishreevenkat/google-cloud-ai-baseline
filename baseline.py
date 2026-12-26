# Week 1 baseline: Python, logic, and basic data literacy

raw_scores = input("Enter 3 test scores, separated by spaces: ")
scores = [float(value) for value in raw_scores.split()]

if len(scores) != 3:
    print("Please enter exactly 3 scores.")
else:
    total = 0

    for score in scores:
        total += score

    average = total / len(scores)

    print("Scores:", scores)
    print("Total:", total)
    print("Average:", average)

    if average >= 50:
        print("Baseline result: average is 50 or higher.")
    else:
        print("Baseline result: average is below 50.")
