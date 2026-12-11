from src.template import execute_templated_text, Template

# execute_templated_text tests

def test_execute_templated_text_single_variable():
  value = "John"
  scope = {"name": value}
  text = "{{ name }}"
  result = execute_templated_text(text, scope)
  assert result == value

def test_execute_templated_text_two_variables():
  value = ("John", "Doe")
  scope = {"first_name": value[0], "last_name": value[1]}
  text = "{{ first_name }} {{ last_name }}"
  result = execute_templated_text(text, scope)
  assert result == " ".join(value)

def test_execute_templated_text_single_evaluation():
  text = "[[ 1 + 2 ]]"
  result = execute_templated_text(text)
  assert result == "3"

def test_execute_templated_text_two_evaluations():
  text = "[[ 1 + 2 ]] + [[ 2 - 1]] = 4"
  result = execute_templated_text(text)
  assert result == "3 + 1 = 4"

def test_execute_templated_text_single_variable_and_evaluation():
  scope = { "three": "3" }
  text = "{{ three }} + [[ 1 + 2 ]] = 6"
  result = execute_templated_text(text, scope)
  assert result == "3 + 3 = 6"

def test_execute_templated_text_mixed():
  scope = { "three": "3" }
  text = "[[ {{three}} + 3 ]]"
  result = execute_templated_text(text, scope)
  assert result == "6"

def test_execute_templated_text_variable_syntax():
  scope = { "three": "3" }
  text = "{{ three }} + {{three}} + {{three }} = 9"
  result = execute_templated_text(text, scope)
  assert result == "3 + 3 + 3 = 9"

# Template class test

def test_template_modyfing_scope():
  scope = { "three": "3" }
  text = "{{ three }} + {{ three }} = 6"
  template = Template(text, scope)
  result = template.execute()
  assert result == "3 + 3 = 6"
  template.scope["three"] = "4"
  result = template.execute()
  assert result == "4 + 4 = 6"

# Exception tests