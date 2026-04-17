contacts ={}

def add():
    name = input('Enter name : ' ,)
    number = input('Enter number : ')

    contacts[name]=number

def view_contact():
    if not contacts:
        print('no contacts found')
    else:
        for name , number in contacts.items():
         print(name , " : " , number)

def search_contact():
   name =input()
   if name in contacts:
      print(contacts)
   else:
      print('not found')
   
   
add()
view_contact()
search_contact()


