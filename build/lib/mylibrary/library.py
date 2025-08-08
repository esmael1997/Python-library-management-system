class Library:
    
    def __init__(self):
        
        self.books = []
        
    def add_book(self, title, author):
        
        self.books.append({"title": title, "author":author})
        
        print(f"add book {title} , wirter {author}")
        
    def remove_book(self,title):
        for book in self.books:
            if book["title"]== title:
                self.books.remove(book)
                print(f"book '{title}' remove.")
                return
            print(f"book '{title}' not found")
            
    def search_book(self,title):
        for book in self.books:
            if book["title"] == title:
                print(f"found: {book['title']} - {book['author']}")
                return book
            print(f"book '{title}' not found")
            return None
    def show_books(self):
        if not self.books:
            print(f"We don't have any books available in the library")
        else:
            print(f"list books")
            for book in self.books:
                print(f" {book['title']} writer {book['author']}")
                          