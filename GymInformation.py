from gym_class import GymInformation

si = GymInformation()

while True:
    print("1 - Add Member")
    print("2 - List Member")
    print("3 - Delete Member")
    print("4 - Exiting")

    choice = int(input("Make Your Choice :"))

    if choice==1:
        first_name=input("First Name:")
        last_name=input("Last Name:")
        phone=input("phone:")
        period=input("period:")
        si.add_member(first_name,last_name,phone,period)
    elif choice==2 :
        si.list_member()
    elif choice==3 :
        Uphone=input("Enter the phone of the contact you want to delete:")
        si.delete_member(Uphone)
    elif choice==4 :
        print("Exiting...")
        break
    else:
        print("Invalid choice,please try again!")
