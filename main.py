goals = []
while True:
    print("""
=======================================
WELCOME TO
    Next Step
=======================================

Choose an option:
1.Add Goal
2.Edit Goal
3.Track goal
4.Exit
    """)
    userInput = input("Choose your option(in numbers): ")
    if userInput == "1":
        print("Oh Sure,fill out the bottom details and it will be added to ur goals")
        name = input("Enter the name of your goal: ")
        description = input("Enter description(optional): ")
        priority = input("Priority(High/Medium/Low): ")
        sub_goals = []
        while True:
            num_input = int(input("How many sub_goals do you wanna add: "))
            if num_input <= 0:
                print("Sry but you have to add a subgoal first")
            elif num_input > 25:
                print("Sorry you can't add more than 25 sub goals")
            else:
                for i in range(num_input):
                    name = input(f"Enter subGoal{i+1} name: ")
                    description = input("Enter description(optional): ")
                    subGoal = {
                        "Name": name,
                        "Description": description,
                    }
                    sub_goals.append(subGoal)
                break

        goal = {
            "name": name,
            "description": description,
            "priority": priority,
            "progress": 0,
            "SubGoals": sub_goals
        }
        goals.append(goal)
        print("Done.")
    elif userInput == "2":
        print("Oki for now it will do nothing")
        break
    elif userInput == "3":
        print("K wait")
        break
    elif userInput == "4":
        print("Oh Oki :(")
        break
    else:
        print("Give a number from 1 to 4 and rerun the program")
        break

