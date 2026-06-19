from main import con,cursor

# def insert_department():
    
#     department_name = input("Enter Department Name : ")
#     department_location = input("Enter Department Location : ")
    
#     sql = """
#     insert into department (department_name,department_location)
#     values (%s,%s)
#     """
    
#     values = (department_name,department_location)
    
#     cursor.execute(sql,values)
#     con.commit()
    
#     print("Department inserted Successfully !")
    
# # insert_department()
def insert_department(department_name, department_location):

    sql = """
    insert into department (department_name, department_location)
    values (%s, %s)
    """

    values = (department_name, department_location)

    cursor.execute(sql, values)
    con.commit()

    print("Department inserted Successfully !")


# def show_department():
    
#     sql = "select * from department"
    
#     cursor.execute(sql)
    
#     # data = cursor.fetchall()

#     # for row in data:
#     #     print(row)
#     return cursor.fetchall()

def show_department():

    sql = "select * from department"

    cursor.execute(sql)

    return cursor.fetchall()
        
# show_department()

# def update_department():

#     department_name = input("Enter Department Name to Update : ")

#     new_name = input("Enter New Department Name : ")
#     new_location = input("Enter New Department Location : ")

#     sql = """
#     update department
#     set department_name = %s,
#         department_location = %s
#     where department_name = %s
#     """

#     values = (new_name, new_location, department_name)

#     cursor.execute(sql, values)

#     con.commit()

#     print("Department Updated Successfully !")

def update_department(old_name, new_name, new_location):

    sql = """
    update department
    set department_name = %s,
        department_location = %s
    where department_name = %s
    """

    values = (new_name, new_location, old_name)

    cursor.execute(sql, values)
    con.commit()

    print("Department Updated Successfully !")
    
# def delete_department():

#     department_name = input("Enter Department Name to Delete : ")

#     sql = """
#     delete from department
#     where department_name = %s
#     """

#     values = (department_name,)

#     cursor.execute(sql, values)

#     con.commit()

#     print("Department Deleted Successfully !")

def delete_department(department_name):

    sql = """
    delete from department
    where department_name = %s
    """

    values = (department_name,)

    cursor.execute(sql, values)
    con.commit()

    print("Department Deleted Successfully !")
    
    
# insert_department()
# delete_department()

# show_department()
