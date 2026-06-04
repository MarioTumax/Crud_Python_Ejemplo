#importa la libreria mysql.conecnector para conectar Python con MySQL
import mysql.connector

#Define una funcion llamada obtener_conexion
def obtener_conexion():
    #Define la conexion con la base de datos MySQL
    conexion= mysql.connector.connect(
        #Indica que MySQL esta instalado en la misma computadora
        host = "localhost",
        #Indica el usuario de MySQL
        user = "root",
        #indica la contraseña del usuario root de MySQL
        password = "123456789",
        #Indica el nombre de la base de datos que se va a utilizar
        database = "biblioteca_db"
    )

    #Devuelve la conexion para poder usarla en otro archivos
    return conexion