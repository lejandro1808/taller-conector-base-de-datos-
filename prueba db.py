import mysql.connector


conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="nose",
    database="company33"
)

cursor = conexion.cursor()

#insertar
def insertar(nombre, edad):
    sql = "INSERT INTO usuarios (nombre, edad) VALUES (%s, %s)"
    valores = (nombre, edad)
    cursor.execute(sql, valores)
    conexion.commit()
    print("Usuario agregado")

# Consultar
def mostrar():
    cursor.execute("SELECT * FROM usuarios")
    resultados = cursor.fetchall()

    print("\nLista de usuarios:")
    for fila in resultados:
        print(fila)

#Actualizar
def actualizar(id, nombre, edad):
    sql = "UPDATE usuarios SET nombre=%s, edad=%s WHERE id=%s"
    valores = (nombre, edad, id)
    cursor.execute(sql, valores)
    conexion.commit()
    print("Usuario actualizado")

# Eliminar
def eliminar(id):
    sql = "DELETE FROM usuarios WHERE id=%s"
    valores = (id,)
    cursor.execute(sql, valores)
    conexion.commit()
    print("Usuario eliminado")


while True:
    print("\n1. Insertar")
    print("2. Mostrar")
    print("3. Actualizar")
    print("4. Eliminar")
    print("5. Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        edad = int(input("Edad: "))
        insertar(nombre, edad)

    elif opcion == "2":
        mostrar()

    elif opcion == "3":
        id = int(input("ID a actualizar: "))
        nombre = input("Nuevo nombre: ")
        edad = int(input("Nueva edad: "))
        actualizar(id, nombre, edad)

    elif opcion == "4":
        id = int(input("ID a eliminar: "))
        eliminar(id)

    elif opcion == "5":
        break

conexion.close()
