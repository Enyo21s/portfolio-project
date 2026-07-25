empleados = ["HR-0482", "IT-6291", "IT-1024", "MK-9931", "IT-8822"]
for emp_id in empleados:
    department = emp_id[:2]
    number = int(emp_id[3:])
    print(f"{department}, {number}") 
    if department == "IT" and number >= 5000:
        print(f"Acceso a servidores concedido: {emp_id}")
    elif department == "IT" and number < 5000:
        print(f"Acceso denegado. Requiere actualización de credencial: {emp_id}")
    else:
        print(f"Acceso denegado por área: {emp_id}")