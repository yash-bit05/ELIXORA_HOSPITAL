from main import cursor,con

def insert_appointment(appointment_date,appointment_time,patient_id,doctor_id):    
    
    sql = """
    insert into appointment (appointment_date,appointment_time,patient_id,doctor_id)
    values(%s,%s,%s,%s)
    """
    
    values = (
        appointment_date,
        appointment_time,
        patient_id,
        doctor_id
    )
    
    cursor.execute(sql,values)
    
    con.commit()
    
    print("Appointment Inserted Successfully !...")
    
# insert_appointment()

    
def show_appointment():
    
    sql = """
    select * from appointment
    """
    
    cursor.execute(sql)

    # data = cursor.fetchall()
    
    # for row in data:
    #     print(row)
    
    return cursor.fetchall()
        
# show_appointment()

# def update_appointment():

def update_appointment(old_appointment_date,new_appointment_date,new_appointment_time,new_patient_id,new_doctor_id):

    sql = """
    update appointment
    set appointment_date = %s,
        appointment_time = %s,
        patient_id = %s,
        doctor_id = %s
    where appointment_date = %s
    """

    values = (
        new_appointment_date,
        new_appointment_time,
        new_patient_id,
        new_doctor_id,
        old_appointment_date
    )

    cursor.execute(sql, values)

    con.commit()

    print("Appointment Updated Successfully !")

# insert_appointment()
# insert_appointment()
# update_appointment()

# show_appointment()

def delete_appointment(appointment_date):

    sql = """
    delete from appointment 
    where appointment_date = %s
    """

    values = (appointment_date,)

    cursor.execute(sql, values)

    con.commit()

    print("Appointment Deleted Successfully !")

# delete_appointment()
# show_appointment()