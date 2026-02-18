import sqlite3
#  Connect to sqlite
connection =sqlite3.connect("university.db")


# cursor:[inserting creating, recor, create table,retrieve]
cursor=connection.cursor()

# create a table
table_info="""
Create table STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25), SECTION VARCHAR(25),MARKS INT,Id INT);
"""
cursor.execute(table_info)

table2_info="""
Create table EMPLOYEE(NAME VARCHAR(25), CAST VARCHAR(25), Id INTEGER PRIMARY KEY AUTOINCREMENT);
"""
cursor.execute(table2_info)


table3_info="""CREATE TABLE Persons (
    image BLOB NOT NULL,
    PersonID INTEGER PRIMARY KEY,
    FirstName NVARCHAR(50),
    LastName NVARCHAR(50)
);"""
cursor.execute(table3_info)


table4_info="""CREATE TABLE Orders (
    OrderID INT NOT NULL  PRIMARY KEY,       
    OrderNumber INT,
    PersonID INTEGER,                         
    FOREIGN KEY (PersonID) REFERENCES Persons(PersonID)); 

"""
cursor.execute(table4_info)

# Insert some more records
cursor.execute('''Insert Into STUDENT values('Krish','Artificial intelligence','A',90, 3)''')
cursor.execute('''Insert Into STUDENT values('Shreeya','Javascript','B',98, 4)''')
cursor.execute('''Insert Into STUDENT values('Asiya','html','C',70, 5)''')
cursor.execute('''Insert Into STUDENT values('Shishir','Java','S',99, 6)''')


cursor.execute("INSERT INTO EMPLOYEE (NAME, CAST) VALUES ('John', 'Kc');")
cursor.execute("INSERT INTO EMPLOYEE (NAME, CAST) VALUES ('Arya', 'Kc');")
cursor.execute("INSERT INTO EMPLOYEE (NAME, CAST) VALUES ('Sansa', 'Kc');")

cursor.execute('''INSERT INTO Persons (PersonID, FirstName, LastName) VALUES
(1, 'John', 'Doe'),
(2, 'Jane', 'Smith'),
(3, 'Alice', 'Johnson');''')


cursor.execute('''INSERT INTO Orders (OrderID, OrderNumber, PersonID) VALUES
(101, 1001, 1), 
(102, 1002, 2),
(103, 1003, 3),
(104, 1004, 1);''')

print("Inserted records are")

# data = cursor.execute('''Select * From STUDENT''','''Select * From EMPLOYEE''')
student = cursor.execute('''Select * From STUDENT''')

for row in student:
    print(row)


employee = cursor.execute('''Select * From EMPLOYEE''')

for row in employee:
    print(row)

persons = cursor.execute('''Select * From Persons''')
for row in persons:
    print(row)

orders = cursor.execute('''Select * From Orders''')
for row in orders:
    print(row)

    # close connection
connection.commit()
connection.close()