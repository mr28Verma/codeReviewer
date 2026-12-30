
import ast
import re
import keyword
from collections import Counter


def analyze_code(code):
    tree = ast.parse(code)
    lines = code.splitlines()

    functions = []
    classes = []
    variables = []
    function_lengths = []
    comments = []
    non_empty_lines = []

    loops = 0
    conditions = 0
    imports = 0
    returns = 0
    exceptions = 0
    decorators = 0
    comprehensions = 0
    lambdas = 0
    boolean_operations = 0
    nested_blocks = 0

    for line in lines:
        stripped = line.strip()

        if stripped:
            non_empty_lines.append(stripped)

            if stripped.startswith("#"):
                comments.append(stripped)

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            functions.append(node.name)
            function_lengths.append(
                node.end_lineno - node.lineno + 1
            )
            decorators += len(node.decorator_list)

        elif isinstance(node, ast.ClassDef):
            classes.append(node.name)

        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            variables.append(node.id)

        elif isinstance(node, (ast.For, ast.While)):
            loops += 1

        elif isinstance(node, ast.If):
            conditions += 1

        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            imports += 1

        elif isinstance(node, ast.Return):
            returns += 1

        elif isinstance(node, (ast.Try, ast.ExceptHandler)):
            exceptions += 1

        elif isinstance(node, (
            ast.ListComp,
            ast.SetComp,
            ast.DictComp,
            ast.GeneratorExp
        )):
            comprehensions += 1

        elif isinstance(node, ast.Lambda):
            lambdas += 1

        elif isinstance(node, ast.BoolOp):
            boolean_operations += 1

        if isinstance(node, (
            ast.If,
            ast.For,
            ast.While,
            ast.With,
            ast.Try
        )):
            if any(
                isinstance(child, (
                    ast.If,
                    ast.For,
                    ast.While,
                    ast.With,
                    ast.Try
                ))
                for child in ast.iter_child_nodes(node)
            ):
                nested_blocks += 1

    total_lines = len(lines)
    blank_lines = sum(not line.strip() for line in lines)

    variable_names = [
        name for name in variables
        if not keyword.iskeyword(name)
    ]

    all_names = functions + classes + variable_names

    snake_case = sum(
        bool(re.fullmatch(r"[a-z][a-z0-9_]*", name))
        for name in all_names
    )

    camel_case = sum(
        bool(
            re.fullmatch(r"[a-z][a-zA-Z0-9]*", name)
            and re.search(r"[A-Z]", name)
        )
        for name in all_names
    )

    single_letter_names = sum(
        len(name) == 1 for name in all_names
    )

    descriptive_names = sum(
        len(name) >= 8 for name in all_names
    )

    line_lengths = [
        len(line) for line in lines if line.strip()
    ]

    duplicate_lines = sum(
        count - 1
        for count in Counter(non_empty_lines).values()
        if count > 1
    )

    def average(values):
        return sum(values) / len(values) if values else 0

    return {
        "total_lines": total_lines,
        "blank_lines": blank_lines,
        "comment_lines": len(comments),
        "functions": len(functions),
        "classes": len(classes),
        "loops": loops,
        "conditions": conditions,
        "imports": imports,
        "variables": len(variables),
        "average_function_length": average(function_lengths),
        "average_function_name_length": average(
            [len(name) for name in functions]
        ),
        "average_variable_name_length": average(
            [len(name) for name in variable_names]
        ),
        "snake_case_names": snake_case,
        "camel_case_names": camel_case,
        "single_letter_names": single_letter_names,
        "descriptive_names": descriptive_names,
        "return_statements": returns,
        "exception_handling": exceptions,
        "decorators": decorators,
        "comprehensions": comprehensions,
        "lambda_expressions": lambdas,
        "boolean_operations": boolean_operations,
        "nested_blocks": nested_blocks,
        "average_line_length": average(line_lengths),
        "duplicate_lines": duplicate_lines
    }
