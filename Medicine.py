from main import cursor, con

def insert_medicine(medicine_name,company_name,price,stock,diagnosis_id):

    sql = """
    insert into medicine
    (medicine_name, company_name, price, stock, diagnosis_id)
    values(%s,%s,%s,%s,%s)
    """

    values = (
        medicine_name,
        company_name,
        price,
        stock,
        diagnosis_id
    )

    cursor.execute(sql, values)

    con.commit()

    print("Inserted Medicine Successfully !...")

# insert_medicine()
# insert_medicine("virtual's","noxi",120,500,1)

def show_medicine():

    sql = "select * from medicine"

    cursor.execute(sql)

    # data = cursor.fetchall()

    # for row in data:
    #     print(row)
    return cursor.fetchall()


# show_medicine()

def update_medicine(old_medicine_name,new_medicine_name,new_company_name,new_price,new_stock,new_diagnosis_id):
    
    sql = """
    update medicine
    set medicine_name = %s,
        company_name = %s,
        price = %s,
        stock = %s,
        diagnosis_id = %s
    where medicine_name = %s
    """

    values = (
        new_medicine_name,
        new_company_name,
        new_price,
        new_stock,
        new_diagnosis_id,
        old_medicine_name
    )

    cursor.execute(sql, values)

    con.commit()

    print("Medicine Updated Successfully !")

# update_medicine()
# show_medicine()

def delete_medicine(medicine_name):

    sql = """
    delete from medicine
    where medicine_name = %s
    """

    values = (medicine_name,)

    cursor.execute(sql, values)

    con.commit()

    print("Medicine Deleted Successfully !")

# show_medicine()

# delete_medicine()

# insert_medicine()
# show_medicine()