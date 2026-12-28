import pytest
from src.orm import ORM, ORMConfig, ORMEntity, ORMModel, InvalidORMModel, InvalidORMEntityName, string, integer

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

def test_add_and_get_all():
    db = ORM(ORMConfig().Filename(":memory:"))
    db.migrate_model(TestModel)

    assert db.get_all(TestModel) == []

    db.add(TestModel)

    item = TestModel()
    item.val1 = "world"
    item.val2 = 42
    db.add(item)

    wrapped = TestModel()
    wrapped.val1 = string("wrapped")
    wrapped.val2 = integer(7)
    db.add(wrapped)

    assert db.get_all(TestModel) == [
        {"val1": TEST_STRING_VALUE, "val2": TEST_INTEGER_VALUE},
        {"val1": "world", "val2": 42},
        {"val1": "wrapped", "val2": 7},
    ]

def test_remove():
    db = ORM(ORMConfig().Filename(":memory:"))
    db.migrate_model(TestModel)

    db.add(TestModel)
    item = TestModel()
    item.val1 = "keep"
    item.val2 = 99
    db.add(item)

    null_item = TestModel()
    null_item.val1 = None
    null_item.val2 = 1
    db.add(null_item)

    deleted = db.remove(TestModel)
    assert deleted == 1
    deleted_null = db.remove(null_item)
    assert deleted_null == 1
    assert db.get_all(TestModel) == [{"val1": "keep", "val2": 99}]

def test_invalid_model_and_entity_name():
    db = ORM(ORMConfig().Filename(":memory:"))

    class EmptyNameModel(ORMModel):
        val1 = string("a")

    class NoFieldsModel(ORMModel):
        entity_name = "no_fields"

    with pytest.raises(InvalidORMEntityName):
        db.add(EmptyNameModel)
    with pytest.raises(InvalidORMModel):
        db.get_all(NoFieldsModel)
    with pytest.raises(InvalidORMModel):
        db.remove("not_a_model")