# Calculadora em Python (CLI e GUI)

## Requisitos
- Python 3.12 (ou compatível)
- Windows PowerShell (instruções abaixo)

## Ambiente virtual
Criar venv:
```powershell
python -m venv .venv
```
Ativar venv:
```powershell
.\.venv\Scripts\Activate.ps1
```
Desativar venv:
```powershell
deactivate
```

Se o PowerShell bloquear scripts:
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Executar (linha de comando)
```powershell
python calculadora.py "2 + 3 * (4 - 1) ** 2"
```
Sem argumentos, o modo interativo abre:
```powershell
python calculadora.py
```

## Executar (interface gráfica)
```powershell
python calculadora_gui.py
```

A interface aceita símbolos amigáveis: ×, ÷, ^, vírgula decimal, ±, AC, ⌫ e Ans.

## Lint e formatação (Ruff + Black)
Instalar ferramentas (no venv):
```powershell
python -m pip install -r requirements.txt
```
Checar e corrigir lint:
```powershell
python -m ruff check . --fix
```
Formatar código:
```powershell
python -m black .
```

As configurações estão em `pyproject.toml`.

## Estrutura
- `calculadora.py`: avaliador seguro de expressões e CLI.
- `calculadora_gui.py`: interface gráfica Tkinter.
- `pyproject.toml`: configuração do Ruff/Black.
- `requirements.txt`: ferramentas de desenvolvimento.
- `README.md`: este guia.

## Exemplos suportados
- Operações: `+`, `-`, `*`, `/`, `//`, `%`, `**`
- Funções: `sqrt(16)`, `log(8, 2)`, `sin(pi/2)`, `abs(-3)`, `round(3.14159, 2)`
- Constantes: `pi`, `e`
