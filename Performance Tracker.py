team = [ {"Name": "Tina", "Completed": 10, "Pending": 2, "Bugs":1}, {"Name": "Sweetha", "Completed": 8, "Pending": 3, "Bugs":2}, {"Name": "Abi", "Completed": 12, "Pending": 1, "Bugs":0}]
for member in team:
    Score = (member["Completed"] * 10) - (member["Pending"] * 3) - (member["Bugs"] * 5)
    member["Score"] = Score
for i in range(len(team)):
    for j in range(i + 1, len(team)):
        if team[i]["Score"] < team[j]["Score"]:
            team[i], team[j] = team[j], team[i]
print("Team Performance Report")
print("Rank\tName\tCompleted\tPending\tBugs\tScore")
rank = 1
for m in team:
    print(f"{rank}\t{m['Name']}\t{m['Completed']}\t\t{m['Pending']}\t{m['Bugs']}\t{m['Score']}")
    rank += 1