import re

class VariableNotFoundException(Exception): pass
class EmptyVariableException(Exception): pass
class EmptyEvaluationException(Exception): pass

def execute_templated_text(text: str, scope={}):
  # Find all variables
  for variable in re.finditer(r"\{\{([\s\S]*?)\}\}", text):
    variable_text = variable.group(0)
    variable_name = variable.group(1).strip()
    # Validate variable
    if variable_name == "":
      raise EmptyVariableException()
    if variable_name not in scope:
      raise VariableNotFoundException(f"Variable {variable_name} not found in scope")
    # Apply variable
    text = text.replace(variable_text, str(scope[variable_name]))

  # Evaluation
  for evaluation in re.finditer(r"\[\[(.*?)\]\]", text, re.DOTALL):
    evaluation_text = evaluation.group(0)
    evaluation_code = evaluation.group(1).strip()

    # Validate evaluation
    if evaluation_code == "":
      raise EmptyEvaluationException()

    result = eval(f"[{evaluation_code}]")
    # Handle list result
    if isinstance(result, list):
      result = "\n".join([str(v) for v in result])
    # Apply evaluation
    text = text.replace(evaluation_text, result)

  return text