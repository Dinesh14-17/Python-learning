# Contact Book 

contacts ={}   #dictionary
names_list = []  #list
phone_set =set()   #set to avoid duplicates

while True:
    print("\n1.Add contact")  #\n add space line
    print("2.View contact")
    print("3.Exit")

    # choice = input("Enter your choice: ").strip()
    print("your choice: ",choice)
    if choice == "1":
        name = input("Enter name: ")
        phone = input("enter phone no: ")

        if phone in phone_set:
            print("phone no already exist")
        else:
            contact_tuple = (name,phone)  #tuple
            contacts[name]=contact_tuple
            names_list.append(name) 
            phone_set.add(phone)  
            print("contact Added Successfully")     
        
    elif choice == "2":
        if not contacts:
            print("No contacts found")
        else:
            for name in names_list:
                print(contacts[name])
    elif choice =="3":
        print("Good bye")   
        break                
else:
     print("invalid choice")   
