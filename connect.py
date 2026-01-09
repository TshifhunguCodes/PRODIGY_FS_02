import psycopg2

conn = psycopg2.connect(
       dbname= "EmployeeDB",
       user = "postgres",
       host = "localhost",
       port = "5432",
       password = "Tshifhungu12@"
    )



    
cur = conn.cursor()
username = input("enter username : ")
surname  = input("enter surname : ")
    
while  True:
        idnumber = input("enter your id number : ")
        if len(idnumber) != 13:
            print('id lenght is not equal to 13 retry')
        else:
            break

while True:
        email = input("Enter email it should include @ : ")
        if "@" in email:
            break
        else:
            print("your email doesnt include @ : ")

role = input("enter your role : ") 
query = "INSERT INTO employeedb(username,surname,idnumber,email,role)VALUES(%s,%s,%s,%s,%s)"
cur.execute(query,(username,surname,idnumber,email,role))
conn.commit()

print("data inserted")


    
cur = conn.cursor()
while True:
       print("Would you like to see your data")
       username = input("Enter username to continue : ")
       
       select_query = "SELECT * FROM employeedb where username = %s"
       cur.execute(select_query,(username,))
       rows = cur.fetchall()
       
       if not rows:
          confirm = input("username not found retry or press 1 to break :")
          if confirm == "1":
            break
          else:
              print("continuing...")
       else:
           print("successful login in")       
           rows = cur.fetchall()
           for row in rows:
               print(row )
           break