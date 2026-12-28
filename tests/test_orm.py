from src.orm import ORM, ORMConfig, ORMEntity, ORMModel, string, integer

TEST_STRING_VALUE = "hello"
TEST_INTEGER_VALUE = 20

class TestModel(ORMModel):
    val1 = string(TEST_STRING_VALUE)
    val2 = integer(TEST_INTEGER_VALUE)
    
def test_model_fields_extraction():
    extracted_fields = ORM.extract_model_fields(TestModel)
    assert extracted_fields == [("val1", "string"), ("val2", "integer")]