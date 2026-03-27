
n = ["Picard", "Riker", "Data", "Worf"]
r = ["Captain", "Commander", "Lt. Commander", "Lieutenant"]
d = ["Command", "Command", "Operations", "Security"]

active = True


def run_system_monolith():
    print("BOOTING SYSTEM...")
    print("...")
    print("WELCOME TO FLEET COMMAND")


    for loading in range(0,5):#correction 1
        print("Loading module " + str(loading))



while True:
        print("\n--- MENU ---")
        print("1. View Crew")
        print("2. Add Crew")
        print("3. Remove Crew")
        print("4. Analyze Data")
        print("5. Exit")


        opt = input("Select option: ")

        if opt == "1": # correction 2

            print("Current Crew List:")


            for i in range(len(n)):# correction 3
                print(n[i] + " - " + r[i] + " - " + d[i])# correction 4



        elif opt == "2":
            new_name = input("Name: ")#correction 5

            new_rank = input("Rank: ")
            new_div = input("Division: ")

            n.append(new_name)
            print("Crew member added.")
            r.append(new_rank)
            print("rank added")
            d.append(new_div)
            print("division added")


        elif opt == "3":
            rem = input("Name to remove: ")
            if rem in n:## correction 6
                idx = n.index(rem)
            n.pop(idx)
            r.pop(idx)
            d.pop(idx)
            print("Removed.")



        elif opt == "4":
            print("Analyzing...")
            count = 0

            for rank in r:
                if rank == "Captain" or "Commander":
                    count = count + 1
            print("High ranking officers: ", count)# correction 7



        elif opt == "5":
            print("Shutting down.")
            break

        else:
            print("Invalid.")

        # System check based on real data
        if len(n) > 0:
            print("System Check OK")
            print("Database has entries.")
        else:
            print("System Failure")
            print("Database empty.")

    # Simulate idle state meaningfully
fuel = 100
while fuel > 0:
    print("Idling...")
    fuel -= 50

print("End of cycle.")

run_system_monolith()# correction 8






