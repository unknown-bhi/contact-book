contacts ={}

def add():
    name = input('Enter name : ' ,)
    number = input('Enter number : ')

    contacts[name]=number
    print(contacts)
   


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


def delete_contact():
    name =input('Enter the name you want to delete :  ',)
    if name in contacts:
        contacts.pop(name)
        print('name is deletef successfully ')
    else:
       print('name is not found')


while True:

   print('COntact book')
   print('\n add ')
   print('view')
   print('search')
   print('delete')
   print('exit')


   opt =input('enter your choice  ' ).lower()
   if opt == 'add' :
      add()

   elif opt == 'view':
      view_contact()
   elif opt == 'search' :
      search_contact()
   elif opt == 'delete' :
      delete_contact()
   elif opt == 'exit':
      print('program closed')
      break
   else: 
      print('invalid option')

   
   

      

   


