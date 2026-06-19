from main import cursor,con

def insert_nurse(nurse_name,phone_no,salary,department_id):

    sql = """
    insert into nurse
    (nurse_name, phone_no, salary, department_id)
    values(%s,%s,%s,%s)
    """

    values = (
        nurse_name,
        phone_no,
        salary,
        department_id
    )

    cursor.execute(sql, values)

    con.commit()

    print("Inserted Nurse Successfully !...")


# insert_nurse()


def show_nurse():

    sql = "select * from nurse"

    cursor.execute(sql)

    # data = cursor.fetchall()

    # for row in data:
    #     print(row)
    return cursor.fetchall()


# show_nurse()

def update_nurse(old_nurse_name,new_nurse_name,new_phone_no,new_salary,new_department_id):

    sql = """
    update nurse
    set nurse_name = %s,
        phone_no = %s,
        salary = %s,
        department_id = %s
    where nurse_name = %s
    """

    values = (
        new_nurse_name,
        new_phone_no,
        new_salary,
        new_department_id,
        old_nurse_name
    )

    cursor.execute(sql, values)

    con.commit()

    print("Nurse Updated Successfully !")

# update_nurse()
# show_nurse()

def delete_nurse(nurse_name):

    sql = """
    delete from nurse
    where nurse_name = %s
    """

    values = (nurse_name,)

    cursor.execute(sql, values)

    con.commit()

    print("Nurse Deleted Successfully !")


# show_nurse()
# delete_nurse()

# insert_nurse()
# show_nurse()