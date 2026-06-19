from main import cursor, con

# diagnosis relet of ptient and doctor ID ID ID ......

def insert_emergency_case(emergency_date,emergency_type,bp_level,patient_id,doctor_id):

    sql = """
    insert into emergency_case
    (emergency_date, emergency_type, BP_level, patient_id, doctor_id)
    values(%s,%s,%s,%s,%s)
    """

    values = (
        emergency_date,
        emergency_type,
        bp_level,
        patient_id,
        doctor_id
    )

    cursor.execute(sql, values)

    con.commit()

    print("Inserted Emergency Case Successfully !...")


# insert_emergency_case()


def show_emergency_case():

    sql = "select * from emergency_case"

    cursor.execute(sql)

    # data = cursor.fetchall()

    # for row in data:
    #     print(row)
    return cursor.fetchall()


# show_emergency_case()
def update_emergency_case(old_emergency_type,new_emergency_date,new_emergency_type,new_bp_level,new_patient_id,new_doctor_id):

    sql = """
    update emergency_case
    set emergency_date = %s,
        emergency_type = %s,
        BP_level = %s,
        patient_id = %s,
        doctor_id = %s
    where emergency_type = %s
    """

    values = (
        new_emergency_date,
        new_emergency_type,
        new_bp_level,
        new_patient_id,
        new_doctor_id,
        old_emergency_type
    )

    cursor.execute(sql, values)

    con.commit()

    print("Emergency Case Updated Successfully !")
    

# show_emergency_case()
# update_emergency_case()
# show_emergency_case()


def delete_emergency_case(emergency_type):

    sql = """
    delete from emergency_case
    where emergency_type = %s
    """

    values = (emergency_type,)

    cursor.execute(sql, values)

    con.commit()

    print("Emergency Case Deleted Successfully !")

# show_emergency_case()
# delete_emergency_case()


# insert_emergency_case()
# show_emergency_case()