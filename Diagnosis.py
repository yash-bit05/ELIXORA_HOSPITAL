from main import cursor,con

def insert_diagnosis(diagnosis_name,diagnosis_time,remark,patient_id,doctor_id):

    sql = """
    insert into diagnosis
    (diagnosis_name, diagnosis_time, remark, patient_id, doctor_id)
    values(%s,%s,%s,%s,%s)
    """

    values = (
        diagnosis_name,
        diagnosis_time,
        remark,
        patient_id,
        doctor_id
    )

    cursor.execute(sql, values)

    con.commit()

    print("Inserted Diagnosis Successfully !...")


# insert_diagnosis()

def show_diagnosis():

    sql = "select * from diagnosis"

    cursor.execute(sql)

    # data = cursor.fetchall()

    # for row in data:
    #     print(row)
    
    return cursor.fetchall()


# show_diagnosis()
# show_diagnosis()
def update_diagnosis(old_diagnosis_name,new_diagnosis_name,new_diagnosis_time,new_remark,new_patient_id,new_doctor_id):

    sql = """
    update diagnosis
    set diagnosis_name = %s,
        diagnosis_time = %s,
        remark = %s,
        patient_id = %s,
        doctor_id = %s
    where diagnosis_name = %s
    """

    values = (
        new_diagnosis_name,
        new_diagnosis_time,
        new_remark,
        new_patient_id,
        new_doctor_id,
        old_diagnosis_name
    )

    cursor.execute(sql, values)

    con.commit()

    print("Diagnosis Updated Successfully !")

# update_diagnosis()
# show_diagnosis()

def delete_diagnosis(diagnosis_name):

    sql = """
    delete from diagnosis
    where diagnosis_name = %s
    """

    values = (diagnosis_name,)

    cursor.execute(sql, values)

    con.commit()

    print("Diagnosis Deleted Successfully !")

# show_diagnosis()
# delete_diagnosis()


# insert_diagnosis()
# show_diagnosis()    