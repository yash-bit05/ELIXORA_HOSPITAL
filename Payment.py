from main import cursor, con

def insert_payment(amount,payment_method,payment_date,patient_id,diagnosis_id):

    sql = """

    insert into payment

    (amount, payment_method, payment_date, patient_id, diagnosis_id)

    values(%s,%s,%s,%s,%s)

    """
    values = (
        amount,
        payment_method,
        payment_date,
        patient_id,
        diagnosis_id
    )



    cursor.execute(sql, values)



    con.commit()



    print("Inserted Payment Successfully !...")

# insert_payment()

def show_payment():
    sql = "select * from payment"
    cursor.execute(sql)
    # data = cursor.fetchall()
    # for row in data:

    #     print(row)
    return cursor.fetchall()


# show_payment()
def update_payment(old_payment_method,old_payment_date,new_amount,new_payment_method,new_payment_date,new_patient_id,new_diagnosis_id):
    sql = """
    update payment
    set amount = %s,
        payment_method = %s,
        payment_date = %s,
        patient_id = %s,
        diagnosis_id = %s
    where payment_method = %s
    and payment_date = %s
    """
    values = (
        new_amount,
        new_payment_method,
        new_payment_date,
        new_patient_id,
        new_diagnosis_id,
        old_payment_method,
        old_payment_date
    )

    cursor.execute(sql, values)
    con.commit()
    print("Payment Updated Successfully !")

# update_payment()
# show_payment()
def delete_payment(payment_method,payment_date):
    sql = """
    delete from payment
    where payment_method = %s
    and payment_date = %s
    """
    values = (
        payment_method,
        payment_date
    )
    cursor.execute(sql, values)
    con.commit()
    print("Payment Deleted Successfully !")

# show_payment()
# delete_payment()

# insert_payment()

# show_payment()