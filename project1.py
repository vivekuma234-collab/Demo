# Database
books=[]
issued_books=[]
#& add_book Function
def add_book():
    name=input('Enter the Book Name: ')
    books.append(name)
    print(name,'is added.')

#^ show_books Functioin
def show_books(): 
    if len(books)==0:
        print('No Books')
    else: 
        print('Avaliable Books: ')
        for book in books: 
            print(book)


#& issue_book Function
def issue_book(): 
    show_books()
    print('-'*20)
    name=input('Enter Book Name: ')
    if name in books: 
        books.remove(name)
        issued_books.append(name)
        print(name,'is issued.')
    else: 
        print(name,'is not available. ')


#^ return_book()
def return_book(): 
    name =input('Enter Book Name: ')
    if name in issued_books: 
        issued_books.remove(name)
        books.append(name)
        print(name,'is returned')
    else: 
        print(name,'was not issed from library.')
    

#todo library Function
def library(): 
    while True: 
        print('-'*30)
        print('Menu')
        print('1.Add Book')
        print('2.Show Books')
        print('3.Issue Book')
        print('4.Return Book')
        print('5.Exit')
        print('-'*30)

        choice = int(input('Enter you choice: '))
        print('-'*30)
        if choice==1:
            add_book()
        elif choice==2:
            show_books()
        elif choice==3:
            issue_book()
        elif choice==4: 
            return_book()
        elif choice==5:
            print('Thank You')
            break
        else: 
            print('Invalid choice')
library()















