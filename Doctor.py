from main import cursor,con

# def insert_doctor():
    
#     doctor_name = input("Enter Doctor name : ")
#     specialization = input("Enter Specialization : ")
#     phone_no = input("Enter Phone_No : ")
#     salary = float(input("Enter Salary : "))
    
#     department_id = int(input("Enter department id : "))
    
#     sql = """
#     insert into doctor (doctor_name,specialization,phone_no,salary,department_id)
#     values(%s,%s,%s,%s,%s)
#     """
#     values = (
#         doctor_name,
#         specialization,
#         phone_no,
#         salary,
#         department_id
#     )
    
#     cursor.execute(sql,values)
    
#     con.commit()
    
#     print("Inserted Doctor Successfully...")

def insert_doctor(doctor_name, specialization, phone_no, salary, department_id):

    sql = """
    insert into doctor
    (doctor_name, specialization, phone_no, salary, department_id)
    values (%s,%s,%s,%s,%s)
    """

    values = (
        doctor_name,
        specialization,
        phone_no,
        salary,
        department_id
    )

    cursor.execute(sql, values)
    con.commit()

    print("Doctor Inserted Successfully!")

# insert_doctor()    


# def show_doctor():
    
#     sql = "select * from doctor"

#     cursor.execute(sql)
    
#     # data = cursor.fetchall()
    
#     # for row in data:
#     #     print(row)
#     return cursor.fetchall()

def show_doctor():

    sql = "select * from doctor"

    cursor.execute(sql)

    return cursor.fetchall()
        
# show_doctor()


# def update_doctor():

#     doctor_name = input("Enter Doctor Name to Update : ")

#     new_name = input("Enter New Doctor Name : ")
#     new_specialization = input("Enter New Specialization : ")
#     new_phone_no = input("Enter New Phone Number : ")
#     new_salary = float(input("Enter New Salary : "))
#     new_department_id = int(input("Enter New Department ID : "))

#     sql = """
#     update doctor
#     set doctor_name = %s,
#         specialization = %s,
#         phone_no = %s,
#         salary = %s,
#         department_id = %s
#     where doctor_name = %s
#     """

#     values = (
#         new_name,
#         new_specialization,
#         new_phone_no,
#         new_salary,
#         new_department_id,
#         doctor_name
#     )

#     cursor.execute(sql, values)

#     con.commit()

#     print("Doctor Updated Successfully !")
    
def update_doctor(old_name,
                  new_name,
                  new_specialization,
                  new_phone_no,
                  new_salary,
                  new_department_id):

    sql = """
    update doctor
    set doctor_name = %s,
        specialization = %s,
        phone_no = %s,
        salary = %s,
        department_id = %s
    where doctor_name = %s
    """

    values = (
        new_name,
        new_specialization,
        new_phone_no,
        new_salary,
        new_department_id,
        old_name
    )

    cursor.execute(sql, values)
    con.commit()

    print("Doctor Updated Successfully!")
# insert_doctor()

# update_doctor()
    
# show_doctor()

# def delete_doctor():

#     doctor_name = input("Enter Doctor Name to Delete : ")

#     sql = """
#     delete from doctor
#     where doctor_name = %s
#     """

#     values = (doctor_name,)

#     cursor.execute(sql, values)

#     con.commit()

#     print("Doctor Deleted Successfully !")

def delete_doctor(doctor_name):

    sql = """
    delete from doctor
    where doctor_name = %s
    """

    values = (doctor_name,)

    cursor.execute(sql, values)
    con.commit()

    print("Doctor Deleted Successfully!")

# insert_doctor()
# show_doctor()
# delete_doctor() 

# update_doctor()

# show_doctor()