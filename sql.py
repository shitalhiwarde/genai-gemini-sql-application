import sqlite3
connection=sqlite3.connect("Naresh_it_employee1.db")
cursor=connection.cursor()


table_info="""
create table Naresh_it_employee(employee_name varchar(30),
                      employee_role varchar(30),
                      employee_salary FLOAT);
"""
cursor.execute(table_info)  
cursor.execute('''insert Into Naresh_it_employee
               value('Omkar Nallagoni','Data Science',75000)''')                    
cursor.execute('''insert Into Naresh_it_employee
               value('pani','Data Science',90000)''')                    
cursor.execute('''insert Into Naresh_it_employee
               value('rani','Data Science',76000)''')                    
cursor.execute('''insert Into Naresh_it_employee
               value('shital','Data Science',80000)''')                    
cursor.execute('''insert Into Naresh_it_employee
               value('naga','Data Science',70000)''')                    


connection.commit()
connection.close()