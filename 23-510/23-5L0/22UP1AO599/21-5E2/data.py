import mysql.connector
from mysql.connector import Error
try:
 connection=mysql.conector.connect(host='localhost',database='employeeDB',charset='utf8',user='root',password='root')
 print("connected")
 sql_select_Query="SELECT*FROMemployee"
 cursor=connection.cursor()
 cursor.execute(sql_select_Query)
 records=cursor.fetchall()
 print("Total number opf rows in employee is:",cursor.rowcount)
 print("\nPrinting each employee record")
 for row in records:
        print("Id=",row[0],"\n")
        print("Name=",row[1],"\n")
        print("Address =",row[2])
        print("Join date =",row[3],"\n")
except Error as e:
         print("Error reading data from MySQL table",e)
         connection.close()
         cursor.close()
         print("MySQL connection is closed")

import mysql.connector
from mysql.connector import  Error
try:
        mydb=mysql.connector.connect(host='localhost',database='employeeDB',charset='utf8',user='root',password='root')
        mycursor=mydb.cursor()
        sql="INSERT INTO employee(id,Name,empaddress,edoj)VALUES(%s,%s,%s,%s)"
        val=[
              (2111,'rubesh','Lowstreet4','2019-09-12'),
              (2121,'siva','Apple st652','2019-09-12'),
              ]
        mycursor.executemany(sql,val)
        mydb.commit()
        print(mycursor.rowcount,"was inserted.")
except Error as e:
            print("Error reading data from MySQL table",e)
finally:
               if mydb.isP_connected():
                   mydb.close()
                   #cursor.close()
                   print("MySQL connection is closed")

      
