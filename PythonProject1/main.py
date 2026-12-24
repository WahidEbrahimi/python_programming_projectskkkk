scores = [98, 68, 66, 94, 88, 79, 82, 49]
print("scores: ",scores)
minimum = min(scores)
maximum = max(scores)
average = sum(scores) / len(scores)

print("Min:", minimum)
print("Max:", maximum)
print("Average:", average)
passing_scores = [score for score in scores if score >= 60]
print("Passing Scores:", passing_scores)
scores_set = set(scores)
print("Scores Set:", scores_set)
