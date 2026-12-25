ratings = (5, 4, 3, 5, 2, 5, 4, 1, 5, 4)

total = len(ratings)
fivestar = ratings.count(5)
onestar = ratings.count(1)

percentage = (fivestar / total) * 100
first_occurrence = ratings.index(5)
last_three_ratings = ratings[-3:]

print("Total Ratings:", total)
print("Five-Star Ratings:", fivestar)
print("One-Star Ratings:", onestar)
print("Five-Star Percentage:", percentage, "%")
print("First Five-Star Index:", first_occurrence)
print("Last Three Ratings:", last_three_ratings)

if percentage >= 40:
    print("Highly Recommended")
else:
    print("Needs Improvement")