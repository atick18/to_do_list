list_item=[]
def vew_list():
    i=1
    print(f"The list item is->{len(list_item)}")
    for x in list_item:
        print(i,".",x)
        i+=1
    while True:
        x=(input("Entre M for Maim Manu and E For Exit:")).lower()
        if x=='m':
            to_do()
        elif x=='e':
            exit()
        else:
            print("Enter valide word....")


def add_list():
    while True:
        item=input("Enter the task(E for exit and M for main manu)->")
        if item.lower()=="e":
            exit()
        elif item.lower()=="m":
            to_do()
        list_item.append([item, "Pending"])


def update_list():
    while True:
        item=input("Enter the priviouse item (Enter M for main manu and E for exit)->")
        if item.lower()=='m':
            to_do()
        elif item.lower()=='e':
            exit()
        bo=True
        for i in range(len(list_item)):
            if list_item[i][0]==item:
                up=input("Enter the new item name->")
                list_item[i][0]=up
                print(f'You  are successfully add {item} to {up}')
                bo=False
                break
        if bo==True:
            print("item not found...!")


def complite_list():
    while True:
        item=input("Enter the item name(Enter M for Marn Mainu and E for exit)->")
        if item.lower()=="m":
            to_do()
        elif item.lower()=="e":
            exit()    
        bo=True
        for i in range(len(list_item)):
            if list_item[i][0]==item:
                list_item[i][1]="Done"
                print("Successfully update the list")
                bo =False
                break
        if bo:
            print("item not found...!")

def delete_list():
    while True:
        val = input("Enter the delete item (Enter M for Main Menu and E for exit)-> ")
        if val.lower() == 'm':
            to_do()
            return
        elif val.lower() == 'e':
            exit()
        found = True
        for i in range(len(list_item)):
            if list_item[i][0] == val:
                list_item.pop(i)
                print("item deleted successfully.")
                found = False
                break

        if found:
            print("item not found...!")


def to_do():
    print ("_____Main Mainu_____")
    print("1. Vew list")
    print("2. Add list")
    print("3. Update list")
    print("4. Mark the complite list")
    print("5. Delete")
    print("6. Exit")
    
    val= int(input("Enter the list numbor-->"))

    if val==1:
        vew_list()
    elif val==2:
        add_list()
    elif val==3:
        update_list()
    elif val==4:
        complite_list()
    elif val==5:
        delete_list()
    elif val==6:
        print("Exist the to do list....")
        exit()
    else:
        print("This is not a valid number...! Enter a valid number")
        to_do()

to_do()