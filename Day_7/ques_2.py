rolls = input("Enter roll numbers (space-separated): ").split()
names = input("Enter names (space-separated): ").split()

roll_dict = {}

for i in range(len(rolls)):
    roll_dict[rolls[i]] = names[i]

print("Roll number to name dictionary:", roll_dict)
