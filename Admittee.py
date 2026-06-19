from main import con, cursor

def insert_admittee(admittee_date,discharge_date,patient_id,doctor_id):    

    sql = """
    insert into admittee (admittee_date,discharge_date,patient_id,doctor_id)
    values(%s,%s,%s,%s)
    """
    
    values = (
        admittee_date,
        discharge_date,
        patient_id,
        doctor_id
    )
    
    
    cursor.execute(sql,values)
    
    con.commit()
    
    print("Insert Admitte Successfully!...")
    
# insert_admittee()   

def show_admittee():
    
    sql = """
    select * from admittee
    """
    
    cursor.execute(sql)
    
    # data = cursor.fetchall()
    
    # for row in data:
        # print(row)
    return cursor.fetchall()

# show_admittee()

def update_admittee(old_admittee_date,old_discharge_date,new_admittee_date,new_discharge_date,new_patient_id,new_doctor_id):

    sql = """
    update admittee
    set admittee_date = %s,
        discharge_date = %s,
        patient_id = %s,
        doctor_id = %s
    where admittee_date = %s
    and discharge_date = %s
    """

    values = (
        new_admittee_date,
        new_discharge_date,
        new_patient_id,
        new_doctor_id,
        old_admittee_date,
        old_discharge_date
    )

    cursor.execute(sql, values)

    con.commit()

    print("Admittee Updated Successfully !") 
    
    
# show_admittee()
# # insert_admittee()
# update_admittee()
# show_admittee()

def delete_admittee(admittee_date,discharge_date):
    sql = """
    delete from admittee
    where admittee_date = %s
    and discharge_date = %s
    """

    values = (
        admittee_date,
        discharge_date
    )

    cursor.execute(sql, values)

    con.commit()

    print("Admittee Deleted Successfully !")
        

# show_admittee()
# delete_admitee()
# show_admittee()

# show_admittee()


