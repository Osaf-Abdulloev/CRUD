# Create Read Update Delete
USERS_INFO = []


def add_new_user():
    new = dict()
    phone = input("Enter Phone number --> ")
    fio = input("Enter full name --> ")

    for i in USERS_INFO:
        if phone in i:
            print("\nThis number already exists!")
            return
        
    new[phone] = fio
    USERS_INFO.append(new)
    print("\nAdd new user successfully!")


def read_user_by_id():
    phone = input("\nEnter Phone number --> ")
    for i in USERS_INFO:
        if phone in i:
            print(f"\nPhone --> {list(i.keys())[0]}  Name --> {list(i.values())[0]}")
            return
    print("\nThis number not found!")


def get_all_user():
    if len(USERS_INFO) == 0:
        print("\nUSERS NOT FOUND!")
    else:
        for i in USERS_INFO:
            print(f"\nPhone --> {list(i.keys())[0]}  Name --> {list(i.values())[0]}")


def update_by_id():
    j = input("Enter Number You want Update --> ")
    for i in USERS_INFO:
        if j in i:
            new_num = input("Enter new number --> ")
            x = i[j]
            del i[j]
            i[new_num] = x
            print("Updated dacsesfulays")
            return
    print("Number epsent")

def update_name():
    q = input("Enter Name You Want Update -->  ")
    for i in USERS_INFO:
        for number, name in i.items():
            if q == name:
                new = input("Enter New Name --> ")
                i[number] = new
                print(f"Your New Name is - {new}" )
                return
    print("No name")



def delete_by_number():
    deluser = input("Enter Number User You Want Delete --> ")
    for i in USERS_INFO:
        if deluser in i:
            USERS_INFO.remove(i)
            print(f'User - {i} Delete By Number')
            return
    print(f"User - {deluser} Not Found")



def delete_by_name():
    name = input("Enter Number User You Want Delete --> ")
    for i in USERS_INFO:
        if name not in i:
            USERS_INFO.remove(i)
            print(f'User - {i} Delete By Name')
            return
    print(f"User - {name} Not Found")


def delet_all():
    h = input("You Want Delete All Users?   y/n --> ")
    if h == 'y' and len(USERS_INFO) >= 1:
        v = input("Are you sure? yes/no --> ")
        if v == 'yes':
            USERS_INFO.clear()
            print("\nALL USERS DELETE!!!")
        else:
            print("Users Not Delete")
    else:
        print("Beusham User Nest")
        return


def exit():
    print("\nDavayyy👋🏻")


def main():
    while True:
        print("""
______________________________
|        CRUD MENU           |
|                            |
|1. Add New User.            |
|2. Get By ID                |
|3. Get All Users            |
|4. Update Users By ID       |
|5. Update Name              |
|6. Delete User By Nymber    |
|7. Delete User By Name      |
|8. Delete All Users         |
|9. Exit.                    |
|____________________________|
""")

        choose = input("Select options --> ")
        match choose:
            case "1":
                add_new_user()
            case "2":
                read_user_by_id()
            case "3":
                get_all_user()
            case "4":
                update_by_id()
            case "5":
                update_name()
            case "6":
                delete_by_number()
            case "7":
                delete_by_name()
            case "8":
                delet_all()
            case "9":
                exit()
                return
            case _:
                print("\nError options")


main()