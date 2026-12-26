# Start with an empty set.
# • Accept three candidate names from the user.
# • Add them to the set.
# • Add the first candidate again and check the total count.
# • Remove one arbitrary candidate and display their name.
# • Display the remaining candidates.
# • Clear the set after the interview session ends.
# • Display the final candidate count.
# Hint: set(), add(), pop(), clear(), len()

candidate1 = input("Enter first candidate name: ")
candidate2 = input("Enter second candidate name: ")
candidate3 = input("Enter third candidate name: ")

candidates = set()
candidates.add(candidate1)
candidates.add(candidate2)
candidates.add(candidate3)

# Adding the first candidate again does not increase the set size.
candidates.add(candidate1)
print("Candidate count:", len(candidates))

removed_candidate = candidates.pop()
print("Removed candidate:", removed_candidate)
print("Remaining candidates:", candidates)

candidates.clear()
print("Final candidate count:", len(candidates))