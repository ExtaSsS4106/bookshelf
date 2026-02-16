import pandas as pd 
import mysql.connector

xl = pd.ExcelFile('Materials_import.xlsx')

df = xl.parse('Materials_import', skiprows=1, header=None)
count = df.shape[1]
print(count)

def fetchdata(row):
    cnx = mysql.connector.connect(
            host="127.0.0.1",
            port=3306,
            user="root",
            password="0000"
        )

    cur = cnx.cursor()
    cur.execute("""INSERT INTO `MPB`.`new_table` (title, type, price_one, count_on_storage, min_count, count_in_package, metrik)
                    VALUES (%s,%s,%s,%s,%s,%s,%s)
                """, row)
    cnx.commit()

    cur.close()
    cnx.close()

for _, x in df.iterrows():
    i = 0
    row = []
    while i < count:
        row.append(x[i])
        i = i + 1
    fetchdata(row)
    print(row)
