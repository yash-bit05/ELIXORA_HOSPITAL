from main import cursor,con

def insert_patient(patient_name,gender,dob,phone_no,address,blood_group,department_id,doctor_id):
       
    sql = """
    insert into patient(patient_name,gender,dob,phone_no,address,blood_group,department_id,doctor_id)
    values(%s,%s,%s,%s,%s,%s,%s,%s)
    """
    
    values = (
        patient_name,
        gender,
        dob,
        phone_no,
        address,
        blood_group,
        department_id,
        doctor_id
    )
    
    cursor.execute(sql,values)
    
    con.commit()
    
    print("Inserted Patient Successfully!...")
    
# insert_patient()
    
    
def show_patient():
    
    sql = "select * from patient"
    
    cursor.execute(sql)
    
    # data = cursor.fetchall()
    
    # for row in data:
    #     print(row)
    return cursor.fetchall()
        
# show_patient()

def update_patient(old_patient_name,new_patient_name,new_gender,new_dob,new_phone_no,new_address,new_blood_group,new_department_id,new_doctor_id):
    
    sql = """
    update patient
    set patient_name = %s,
        gender = %s,
        dob = %s,
        phone_no = %s,
        address = %s,
        blood_group = %s,
        department_id = %s,
        doctor_id = %s
    where patient_name = %s
    """

    values = (
        new_patient_name,
        new_gender,
        new_dob,
        new_phone_no,
        new_address,
        new_blood_group,
        new_department_id,
        new_doctor_id,
        old_patient_name
    )

    cursor.execute(sql, values)

    con.commit()

    print("Patient Updated Successfully !")

# update_patient()
# show_patient()


def delete_patient(patient_name):

    sql = """
    delete from patient
    where patient_name = %s
    """

    values = (patient_name,)

    cursor.execute(sql, values)

    con.commit()

    print("Patient Deleted Successfully !")    

# delete_patient()

# show_patient()
# insert_patient()

# show_patient()


