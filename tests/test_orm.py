from src.orm import ORM, ORMConfig, ORMEntity, ORMModel, string, integer

TEST_STRING_VALUE = "hello"
TEST_INTEGER_VALUE = 20

class TestModel(ORMModel):
    entity_name = "test_model"
    val1 = string(TEST_STRING_VALUE)
    val2 = integer(TEST_INTEGER_VALUE)
    
orm_config = ORMConfig().Filename(":memory:")
orm = ORM(orm_config)
    
def test_model_fields_extraction():
    extracted_fields = ORM.extract_model_fields(TestModel)
    assert extracted_fields == [("val1", "string"), ("val2", "integer")]
    
def test_model_migration():
    query = orm.migrate_model(TestModel)
    assert query == "CREATE TABLE IF NOT EXISTS test_model(val1,val2)"