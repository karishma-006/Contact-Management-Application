# contacts.py
import json
try:
    with open("contacts.json") as f: contacts = json.load(f)
except: contacts = {}

def save(): 
    with open("contacts.json","w") as f: json.dump(contacts,f)

while True:
    print("\n1.Add 2.Edit 3.Delete 4.Search 5.List 6.Quit")
    choice = input("Choose: ")
    
    if choice=="1":
        name = input("Name: "); phone = input("Phone: "); contacts[name]=phone; save()
    elif choice=="2":
        name = input("Name to edit: ")
        if name in contacts:
            contacts[name]=input("New Phone: "); save()
        else: print("Not found")
    elif choice=="3":
        name = input("Name to delete: ")
        if name in contacts: del contacts[name]; save()
        else: print("Not found")
    elif choice=="4":
        name = input("Search name: ")
        print(contacts.get(name,"Not found"))
    elif choice=="5":
        for n,p in contacts.items(): print(n,p)
    elif choice=="6": break
    else: print("Invalid")
