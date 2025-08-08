from mylibrary.library import Library

def menu():
    lib = Library()
    while True:
        print("\n---- Admin System Library ----")
        print("1. Add book")
        print("2. remove book")
        print("3. Search book")
        print("4. Show All books")
        print("5. exit")
        
        choise = input("select:  ")
        
        if choise == "1":
            title = input("title book: ")
            author = input("author: ")
            lib.add_book(title, author)
            
        elif choise == "2":
            title = input("title for remove: ")
            lib.remove_book(title) 
       
        elif choise == "3":
            title = input("title for search: ")
            lib.search_book(title)
            
        elif choise == "4":
            lib.show_books()
            
        elif choise == "5":
            break
        
        else:
            print(f"Invalid option")
            
if __name__ == "__main__":
    menu()    
        