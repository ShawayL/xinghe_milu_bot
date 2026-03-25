from __future__ import annotations

import ast
import math
from typing import Union


Number = Union[int, float]


def _to_float(value: Number) -> float:
    return float(value)


ALLOWED_FUNCTIONS = {
    "sin": lambda x: math.sin(_to_float(x)),
    "cos": lambda x: math.cos(_to_float(x)),
    "tan": lambda x: math.tan(_to_float(x)),
    "asin": lambda x: math.asin(_to_float(x)),
    "acos": lambda x: math.acos(_to_float(x)),
    "atan": lambda x: math.atan(_to_float(x)),
    "sqrt": lambda x: math.sqrt(_to_float(x)),
    "log": lambda x: math.log(_to_float(x)),
    "log10": lambda x: math.log10(_to_float(x)),
    "ln": lambda x: math.log(_to_float(x)),
    "exp": lambda x: math.exp(_to_float(x)),
    "abs": lambda x: abs(_to_float(x)),
    "ceil": lambda x: math.ceil(_to_float(x)),
    "floor": lambda x: math.floor(_to_float(x)),
    "degrees": lambda x: math.degrees(_to_float(x)),
    "radians": lambda x: math.radians(_to_float(x)),
    "round": lambda x, ndigits=0: round(_to_float(x), int(ndigits)),
    "pow": lambda x, y: math.pow(_to_float(x), _to_float(y)),
}

ALLOWED_CONSTANTS = {
    "pi": math.pi,
    "e": math.e,
    "tau": math.tau,
}


class CalculationError(ValueError):
    pass


def calculate(expression: str) -> float:
    expr = expression.strip()
    if not expr:
        raise CalculationError("公式不能为空")

    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as exc:
        raise CalculationError("公式语法错误") from exc

    value = _eval_node(tree.body)
    return float(value)


def _eval_node(node: ast.AST) -> Number:
    if isinstance(node, ast.BinOp):
        left = _eval_node(node.left)
        right = _eval_node(node.right)

        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            return left * right
        if isinstance(node.op, ast.Div):
            if right == 0:
                raise CalculationError("除数不能为 0")
            return left / right
        if isinstance(node.op, ast.Pow):
            return left ** right

        raise CalculationError("仅支持 + - * / ** 运算")

    if isinstance(node, ast.UnaryOp):
        value = _eval_node(node.operand)
        if isinstance(node.op, ast.UAdd):
            return +value
        if isinstance(node.op, ast.USub):
            return -value
        raise CalculationError("不支持的单目运算")

    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise CalculationError("仅支持数字")

    if isinstance(node, ast.Name):
        if node.id in ALLOWED_CONSTANTS:
            return ALLOWED_CONSTANTS[node.id]
        raise CalculationError(f"不支持的标识符: {node.id}")

    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name):
            raise CalculationError("仅支持函数名调用")

        func_name = node.func.id
        func = ALLOWED_FUNCTIONS.get(func_name)
        if func is None:
            raise CalculationError(f"不支持的函数: {func_name}")
        if node.keywords:
            raise CalculationError("不支持关键字参数")

        args = [_eval_node(arg) for arg in node.args]
        try:
            return func(*args)
        except TypeError as exc:
            raise CalculationError(f"函数参数不正确: {func_name}") from exc
        except ValueError as exc:
            raise CalculationError(f"函数定义域错误: {exc}") from exc

    raise CalculationError("表达式包含不支持的内容")
