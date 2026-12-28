import sqlite3

class InvalidORMConfig(Exception): pass
class InvalidORMModel(Exception): pass
class InvalidORMEntityName(Exception): pass

class ORMEntity: pass

class ORMStringEntity(ORMEntity):
    value: str
    
    def __init__(self, value: str): self.value = value

class ORMIntegerEntity(ORMEntity):
    value: int
    
    def __init__(self, value: int): self.value = value

def string(value: str = ""): return ORMStringEntity(value)
def integer(value: int = 0): return ORMIntegerEntity(value)

class ORMModel:
    entity_name: str = ""

class ORMConfig:
    filename: str = "data.db"
    
    def __init__(self):
        pass
    
    def Filename(self, filename: str):
        """Set filename in config"""
        self.filename = filename
        return self

class ORM:
    connection: sqlite3.Connection
    cursor: sqlite3.Cursor
    
    entities: list[str]
    
    def __init__(self, config: ORMConfig):
        if not isinstance(config, ORMConfig): raise InvalidORMConfig()
        self.connection = sqlite3.connect(config.filename)
        self.cursor = self.connection.cursor()
        
    @staticmethod
    def extract_model_fields(model: ORMModel) -> list[tuple[str, str]]:
        """Extract user defined class properties"""
        fields = []
        model_dict = model.__dict__ if isinstance(model, type) else type(model).__dict__
        
        for key, value in model_dict.items():
            if isinstance(value, ORMIntegerEntity): fields.append((key, "integer"))
            if isinstance(value, ORMStringEntity): fields.append((key, "string"))
            
        return fields
        
    @staticmethod
    def validate_model(model: ORMModel) -> tuple[str, list[tuple[str, str]]]:
        model_cls = model if isinstance(model, type) else type(model)
        if not issubclass(model_cls, ORMModel): raise InvalidORMModel()
        entity_name = model.entity_name
        if entity_name == "": raise InvalidORMEntityName()
        fields = ORM.extract_model_fields(model)
        if not fields: raise InvalidORMModel()
        return entity_name, fields
        
    @staticmethod
    def extract_field_values(model: ORMModel, fields: list[tuple[str, str]]) -> list:
        values = []
        for field_name, _ in fields:
            value = getattr(model, field_name)
            values.append(value.value if isinstance(value, ORMEntity) else value)
        return values
        
    def migrate_model(self, model: ORMModel) -> str:
        """Convert python class definition to sqlite create table query"""
        entity_name = model.entity_name
        if entity_name == "": raise InvalidORMEntityName()
        fields = ORM.extract_model_fields(model)
        
        query = []
        query.append(f"CREATE TABLE IF NOT EXISTS {entity_name}(")
        # Types are not fully supported yet
        for index, field in enumerate(fields):
            query.append(field[0])
            if index != len(fields) - 1: query.append(",")
            else: query.append(")")
        
        query = "".join(query)
        self.cursor.execute(query)
        return query
        
    def add(self, model: ORMModel) -> int:
        """Insert a model record into its table and return the row id"""
        entity_name, fields = ORM.validate_model(model)
        columns = ",".join(field[0] for field in fields)
        placeholders = ",".join("?" for _ in fields)
        values = ORM.extract_field_values(model, fields)
        
        query = f"INSERT INTO {entity_name}({columns}) VALUES ({placeholders})"
        self.cursor.execute(query, values)
        self.connection.commit()
        return self.cursor.lastrowid
        
    def remove(self, model: ORMModel) -> int:
        """Delete records matching the model's field values and return affected row count"""
        entity_name, fields = ORM.validate_model(model)
        raw_values = ORM.extract_field_values(model, fields)
        
        conditions = []
        values = []
        for (field_name, _), value in zip(fields, raw_values):
            if value is None:
                conditions.append(f"{field_name} IS NULL")
            else:
                conditions.append(f"{field_name} = ?")
                values.append(value)
                
        query = f"DELETE FROM {entity_name} WHERE {' AND '.join(conditions)}"
        self.cursor.execute(query, values)
        self.connection.commit()
        return self.cursor.rowcount
        
    def get_all(self, model: ORMModel) -> list[dict]:
        """Fetch all records for the given model as a list of dicts"""
        entity_name, fields = ORM.validate_model(model)
        field_names = [field[0] for field in fields]
        columns = ",".join(field_names)
        
        query = f"SELECT {columns} FROM {entity_name}"
        rows = self.cursor.execute(query).fetchall()
        return [dict(zip(field_names, row)) for row in rows]
        