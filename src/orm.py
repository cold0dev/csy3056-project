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
        