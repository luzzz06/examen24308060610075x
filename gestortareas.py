from pymongo import MongoClient
from datetime import datetime

class GestorTareas:
    
    def __init__(self, uri="mongodb://localhost:27017/"):
        self.cliente = MongoClient(uri, serverSelectionTimeoutMS=2000)
        self.db = self.cliente['24308060610075']
        self.usuarios = self.db['usuarios']
        self.usuarios.create_index("email", unique=True)
        
        
        

    def crear_usuario(self, user, email, secreto):
        try:
            self.usuarios.insert_one({
                "user": user,
                "email": email,
                "secreto": secreto,
                "fecha_registro": datetime.now()
            })
            return True
        except Exception as e:
            print(f"Error al crear: {e}")
            return False

    def obtener_usuario_por_email(self, email):
        return self.usuarios.find_one({"email": email})
    
    
    
    
 
        
        # IMPORTANTE: Envolvemos esto en un try para que si Mongo está apagado,
        # la app no se cierre con error al empezar.
        try:
            self.usuarios.create_index("email", unique=True)
        except Exception as e:
            print(f"Aviso: No se pudo conectar a MongoDB o crear índice: {e}")

    def crear_usuario(self, user, email, secreto):
        try:
            # Verificamos que los datos no lleguen vacíos
            if not user or not email or not secreto:
                return False
                
            self.usuarios.insert_one({
                "user": user,
                "email": email,
                "secreto": secreto, # Es el password que usas en el login
                "fecha_registro": datetime.now()
            })
            return True
        except Exception as e:
            print(f"Error al crear usuario: {e}")
            return False

    def obtener_usuario_por_email(self, email):
        try:
            return self.usuarios.find_one({"email": email})
        except Exception as e:
            print(f"Error al buscar usuario: {e}")
            return None