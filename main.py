import eel
import mysql.connector

eel.init("web")


@eel.expose
def fetchdata():
    cnx = mysql.connector.connect(
            host="127.0.0.1",
            port=3306,
            user="root",
            password="0000"
        )

    cur = cnx.cursor()
    cur.execute("SELECT * FROM bookcs_shelf.bookcs")
    data = cur.fetchall()

    
    books = []
    
    for row in data:
        book = {
            "id": row[0],
            "title": row[1],
            "author": row[2],
            "year": row[3],
            "type": row[4]
        }    
        
        books.append(book)    
        
    cur.close()
    cnx.close()
    print(books)
    return books
    

if __name__ == "__main__":
    print("Запуск Eel приложения...")
    eel.start("index.html", size=(700, 600), port=0)





