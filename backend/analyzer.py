
import ast

def analyze_code(code):

    tree = ast.parse(code)
    lines = code.splitlines()

    total_lines = len(lines)

    blank_lines = 0
    comment_lines = 0
    functions = 0
    classes = 0
    loops = 0
    conditions = 0
    imports = 0
    variables = 0

    function_lengths = []

    # Count blank lines and comments

    for line in lines:

        if line.strip() == "":
            blank_lines += 1

        if line.strip().startswith("#"):
            comment_lines += 1

    # Analyse code structure

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):
            functions += 1
            function_lengths.append(
                node.end_lineno - node.lineno + 1
            )

        elif isinstance(node, ast.ClassDef):
            classes += 1

        elif isinstance(node, (ast.For, ast.While)):
            loops += 1

        elif isinstance(node, ast.If):
            conditions += 1

        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            imports += 1

        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            variables += 1

    average_function_length = (
        sum(function_lengths) / len(function_lengths)
        if function_lengths else 0
    )

    result = {
        "total_lines": total_lines,
        "blank_lines": blank_lines,
        "comment_lines": comment_lines,
        "functions": functions,
        "classes": classes,
        "loops": loops,
        "conditions": conditions,
        "imports": imports,
        "variables": variables,
        "average_function_length": average_function_length
    }

    return result


if __name__ == "__main__":

    sample_code = """
# Calculate total

def calculate_sum(a, b):
    result = a + b
    return result

for i in range(5):
    print(i)
"""

    print(analyze_code(sample_code))
