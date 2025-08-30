import sqlite3

class VetRegistry:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(VetRegistry, cls).__new__(cls)
        return cls._instance

    def __init__(self, db_name="vet_registry.db"):
        if not hasattr(self, 'connection') or self.connection is None:
            self.connection = sqlite3.connect(db_name)
            self.cursor = self.connection.cursor()
         
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS patients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    species TEXT
                )
            """)
            self.connection.commit()

    def query(self, sql, params=[]):
        self.cursor.execute(sql, params)
        self.connection.commit()

    def fetch(self):
        return self.cursor.fetchall()

    def close(self):
        if self.connection:
            self.connection.close()
            self.connection = None
            self.cursor = None
        print("Registro cerrado.")



registry1 = VetRegistry()
registry1.query("INSERT INTO patients (name, species) VALUES (?, ?)", ("Firulais", "Perro"))
registry1.query("INSERT INTO patients (name, species) VALUES (?, ?)", ("Michi", "Gato"))

registry1.query("SELECT id, species FROM patients")
print("Pacientes registrados:", registry1.fetch())


registry2 = VetRegistry()
print("¿Misma instancia?", registry1 is registry2)

registry2.query("INSERT INTO patients (name, species) VALUES (?, ?)", ("Bunny", "Conejo"))

registry2.query("SELECT id, species FROM patients")
print("Pacientes registrados en nueva instancia:", registry2.fetch())

registry2.close()
