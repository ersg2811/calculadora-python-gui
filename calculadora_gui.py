import tkinter as tk
from tkinter import messagebox

from calculadora import ExpressaoInvalida, avaliar_expressao


class CalculadoraGUI(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Calculadora")
        self.resizable(False, False)

        self._criar_widgets()

    def _criar_widgets(self) -> None:
        self.var_expr = tk.StringVar()

        entrada = tk.Entry(self, textvariable=self.var_expr, font=("Segoe UI", 16), justify="right")
        entrada.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=8, pady=(8, 4))
        entrada.focus_set()

        # Mapeamento de símbolos exibidos -> expressão interna
        self.display_to_expr = {
            "×": "*",
            "÷": "/",
            "^": "**",
            ",": ".",
        }

        botoes = [
            ["7", "8", "9", "÷"],
            ["4", "5", "6", "×"],
            ["1", "2", "3", "-"],
            ["0", ",", "(", ")"],
            ["%", "^", "+", "±"],
            ["AC", "⌫", "=", "Ans"],
        ]

        for i, linha in enumerate(botoes, start=1):
            for j, rotulo in enumerate(linha):
                btn = tk.Button(
                    self,
                    text=rotulo,
                    width=4,
                    height=2,
                    font=("Segoe UI", 12),
                    command=lambda r=rotulo: self._on_press(r),
                )
                btn.grid(row=i, column=j, sticky="nsew", padx=4, pady=4)

        for c in range(4):
            self.grid_columnconfigure(c, weight=1)

        self.bind("<Return>", lambda _e: self._calcular())
        self.bind("<KP_Enter>", lambda _e: self._calcular())
        self.bind("<Escape>", lambda _e: self._limpar())

        self.ultimo_resultado = None

    def _on_press(self, rotulo: str) -> None:
        if rotulo == "AC":
            self._limpar()
            return
        if rotulo == "⌫":
            atual = self.var_expr.get()
            self.var_expr.set(atual[:-1])
            return
        if rotulo == "=":
            self._calcular()
            return
        if rotulo == "Ans":
            if self.ultimo_resultado is not None:
                self.var_expr.set(self.var_expr.get() + str(self.ultimo_resultado))
            return
        if rotulo == "±":
            atual = self.var_expr.get()
            if not atual:
                self.var_expr.set("-")
                return
            if atual.startswith("-"):
                self.var_expr.set(atual[1:])
            else:
                self.var_expr.set("-" + atual)
            return

        token = self.display_to_expr.get(rotulo, rotulo)
        self.var_expr.set(self.var_expr.get() + token)

    def _limpar(self) -> None:
        self.var_expr.set("")

    def _calcular(self) -> None:
        expr = self.var_expr.get().strip()
        if not expr:
            return
        try:
            # Normalização de símbolos do usuário para o avaliador
            normalizado = (
                expr.replace(",", ".").replace("×", "*").replace("÷", "/").replace("^", "**")
            )
            resultado = avaliar_expressao(normalizado)
        except ExpressaoInvalida as err:
            messagebox.showerror("Erro", str(err))
            return
        self.ultimo_resultado = resultado
        self.var_expr.set(str(resultado))


def main() -> None:
    app = CalculadoraGUI()
    app.mainloop()


if __name__ == "__main__":
    main()
