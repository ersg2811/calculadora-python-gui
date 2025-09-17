import ast
import math
import operator
import sys


class ExpressaoInvalida(Exception):
    """Erro para expressões inválidas ou operações não permitidas."""


ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


# Nomes (funções/constantes) seguros do módulo math
ALLOWED_NAMES = {
    # Constantes
    "pi": math.pi,
    "e": math.e,
    # Funções comuns
    "sqrt": math.sqrt,
    "log": math.log,
    "log10": math.log10,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "abs": abs,
    "round": round,
}


def avaliar_expressao(expressao: str) -> float:
    """Avalia uma expressão matemática de forma segura, suportando
    +, -, *, /, //, %, **, parênteses, sinais unários e funções/constantes permitidas.

    Exemplos:
        "2 + 3 * 4"
        "(10 - 3) ** 2"
        "sqrt(16) + 5 % 2"
        "log(8, 2)"  # log na base 2
    """

    try:
        node = ast.parse(expressao, mode="eval").body
        return _avaliar_node(node)
    except ZeroDivisionError as err:
        raise ExpressaoInvalida("Divisão por zero não é permitida.") from err
    except ExpressaoInvalida:
        raise
    except Exception as err:  # noqa: BLE001
        raise ExpressaoInvalida("Expressão inválida.") from err


def _avaliar_node(node) -> float:
    if isinstance(node, ast.Num):  # Python <3.8 compat
        return node.n
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ExpressaoInvalida("Constante não numérica encontrada.")

    if isinstance(node, ast.BinOp):
        operador = ALLOWED_OPERATORS.get(type(node.op))
        if operador is None:
            raise ExpressaoInvalida("Operador não permitido.")
        esquerdo = _avaliar_node(node.left)
        direito = _avaliar_node(node.right)
        return operador(esquerdo, direito)

    if isinstance(node, ast.UnaryOp):
        operador = ALLOWED_OPERATORS.get(type(node.op))
        if operador is None:
            raise ExpressaoInvalida("Operador unário não permitido.")
        operando = _avaliar_node(node.operand)
        return operador(operando)

    if isinstance(node, ast.Name):
        if node.id in ALLOWED_NAMES:
            return ALLOWED_NAMES[node.id]
        raise ExpressaoInvalida(f"Nome não permitido: {node.id}")

    if isinstance(node, ast.Call):
        func = _avaliar_node(node.func)
        if func not in ALLOWED_NAMES.values():
            raise ExpressaoInvalida("Chamada de função não permitida.")
        args = [_avaliar_node(a) for a in node.args]
        kwargs = {kw.arg: _avaliar_node(kw.value) for kw in node.keywords}
        return func(*args, **kwargs)

    if isinstance(node, ast.Expr):
        return _avaliar_node(node.value)

    raise ExpressaoInvalida("Elemento da expressão não suportado.")


def modo_interativo() -> None:
    print("Calculadora simples (digite 'sair' para encerrar)")
    print(
        "Suporta: +, -, *, /, //, %, **, parênteses e funções: "
        "sqrt, log, log10, sin, cos, tan, abs, round."
    )
    print("Constantes: pi, e\n")
    while True:
        try:
            expressao = input("> ").strip()
        except (EOFError, KeyboardInterrupt):  # noqa: PLE1142
            print("\nEncerrando…")
            return

        if expressao.lower() in {"sair", "exit", "quit"}:
            print("Até mais!")
            return
        if not expressao:
            continue

        try:
            resultado = avaliar_expressao(expressao)
            print(resultado)
        except ExpressaoInvalida as err:
            print(f"Erro: {err}")


def main() -> None:
    # Uso por argumento: python calculadora.py "2+2*3"
    if len(sys.argv) > 1:
        expressao = " ".join(sys.argv[1:])
        try:
            print(avaliar_expressao(expressao))
        except ExpressaoInvalida as err:
            print(f"Erro: {err}")
            sys.exit(1)
    else:
        modo_interativo()


if __name__ == "__main__":
    main()
