valid_ranks = [
    "ensign",
    "lieutenant junior grade",
    "lieutenant",
    "lieutenant commander",
    "commander",
    "captain"
]


def init_database():
    names = ["picard", "riker", "data", "worf"]
    ranks = ["captain", "commander", "lt. commander", "lieutenant"]
    divs = ["command", "command", "operations", "security"]
    ids = [412, 413, 414, 415]
    return names, ranks, divs, ids


names, ranks, divs, ids = init_database()


def display_menu():
    print("\n========== STARFLEET FLEET MANAGER ==========")
    print("1. Add Member")
    print("2. Remove Member")
    print("3. Update Rank")
    print("4. Display Roster")
    print("5. Search crew")
    print("6. Filter by division")
    print("7. Calculate Payroll")
    print("8. Count officers")
    print("9. Exit")
    choice = int(input("Enter your option: "))
    return choice


def add_member(names, ranks, divs, ids):
    member_name = input("Enter candidate full name: ").lower()
    rank1 = input("Enter your rank: ").lower()
    division1 = input("Enter your division: ").lower()
    id_num = int(input("Enter your id: "))

    if id_num in ids:
        print("Member already exists")
        return

    if rank1 not in valid_ranks:
        print("Invalid rank")
        return

    names.append(member_name)
    ranks.append(rank1)
    divs.append(division1)
    ids.append(id_num)

    print("Member added successfully")


def remove_member(names, ranks, divs, ids):
    id2 = int(input("Enter id no: "))

    if id2 not in ids:
        print("Invalid id")
        return

    index = ids.index(id2)

    ids.pop(index)
    names.pop(index)
    ranks.pop(index)
    divs.pop(index)

    print("Member removed successfully")


def update_rank(names, ranks, divs, ids):
    id2 = int(input("Enter id no: "))

    if id2 not in ids:
        print("Invalid id")
        return

    rank2 = input("Enter your rank: ").lower()

    if rank2 not in valid_ranks:
        print("Invalid rank")
        return

    index = ids.index(id2)
    ranks[index] = rank2
    print("Rank updated successfully")


def display_roster(names, ranks, divs, ids):
    for i in range(len(names)):
        print(names[i], ranks[i], divs[i], ids[i])


def search_crew(names, ranks, divs, ids):
    term = input("Enter crew name: ").lower()

    if term in names:
        ind = names.index(term)
        print(names[ind], ranks[ind], divs[ind], ids[ind])
    else:
        print("Crew member not found")


def filter_by_division(names, ranks, divs, ids):
    option = input("Enter command, operations or security: ").lower()
    found = False

    for i in range(len(divs)):
        if divs[i] == option:
            print(names[i], ranks[i], divs[i], ids[i])
            found = True

    if not found:
        print("No crew found in that division")


def calculate_payroll(ranks):
    total = 0

    for r in ranks:
        if r == "captain":
            total += 1000
        elif r == "commander":
            total += 800
        elif r == "lieutenant commander":
            total += 600
        elif r == "lieutenant":
            total += 400
        elif r == "ensign":
            total += 200

    print(f"Total payroll is {total}")


def count_officers(ranks):
    p = 0
    z = 0

    for q in ranks:
        if q == "captain":
            p += 1
        elif q == "commander":
            z += 1

    print(f"The number of captains are {p}")
    print(f"The number of commanders are {z}")


def main():
    student_name = input("Enter your full name: ")
    print(f"Logged in as: {student_name}")

    while True:
        choice = display_menu()

        if choice == 1:
            add_member(names, ranks, divs, ids)
        elif choice == 2:
            remove_member(names, ranks, divs, ids)
        elif choice == 3:
            update_rank(names, ranks, divs, ids)
        elif choice == 4:
            display_roster(names, ranks, divs, ids)
        elif choice == 5:
            search_crew(names, ranks, divs, ids)
        elif choice == 6:
            filter_by_division(names, ranks, divs, ids)
        elif choice == 7:
            calculate_payroll(ranks)
        elif choice == 8:
            count_officers(ranks)
        elif choice == 9:
            print("Exiting Starfleet Manager")
            break
        else:
            print("Invalid option")


main()