
#Program: Problem 5 - Team list from input

team = []

for i in range(3):
    name = input("Player name: ")
    team.append(name)

print("Team:", ", ".join(team))
