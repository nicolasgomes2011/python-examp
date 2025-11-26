#!/usr/bin/env python3
"""
Calculadora Científica com Interface Gráfica
Uma calculadora funcional com todos os recursos de uma calculadora científica.
"""

import tkinter as tk
from tkinter import messagebox
import math
import ast
import operator
import re


class CalculadoraCientifica:
    """Classe principal da calculadora científica."""

    def __init__(self, root):
        """Inicializa a calculadora."""
        self.root = root
        self.root.title("Calculadora Científica")
        self.root.resizable(False, False)
        self.root.configure(bg="#2c3e50")

        # Variáveis
        self.expressao = ""
        self.memoria = 0
        self.angulo_em_graus = True  # True = graus, False = radianos
        self.segundo_nivel = False  # Para funções 2nd

        # Criar widgets
        self._criar_display()
        self._criar_botoes()

        # Bind de teclado
        self.root.bind("<Key>", self._tecla_pressionada)

    def _criar_display(self):
        """Cria o display da calculadora."""
        # Frame do display
        frame_display = tk.Frame(self.root, bg="#2c3e50", padx=10, pady=10)
        frame_display.grid(row=0, column=0, sticky="nsew")

        # Indicador de modo (DEG/RAD)
        self.modo_label = tk.Label(
            frame_display,
            text="DEG",
            font=("Arial", 10),
            bg="#2c3e50",
            fg="#95a5a6",
            anchor="w",
        )
        self.modo_label.pack(fill="x")

        # Display principal
        self.display = tk.Entry(
            frame_display,
            font=("Arial", 24),
            justify="right",
            bd=0,
            bg="#34495e",
            fg="white",
            insertbackground="white",
            width=25,
        )
        self.display.pack(fill="x", ipady=15)

    def _criar_botoes(self):
        """Cria os botões da calculadora."""
        frame_botoes = tk.Frame(self.root, bg="#2c3e50", padx=5, pady=5)
        frame_botoes.grid(row=1, column=0, sticky="nsew")

        # Configuração dos botões científicos
        botoes_cientificos = [
            [
                ("2nd", self._toggle_segundo_nivel, "#7f8c8d"),
                ("DEG", self._toggle_modo_angulo, "#7f8c8d"),
                ("sin", lambda: self._funcao_trig("sin"), "#3498db"),
                ("cos", lambda: self._funcao_trig("cos"), "#3498db"),
                ("tan", lambda: self._funcao_trig("tan"), "#3498db"),
            ],
            [
                ("x²", lambda: self._inserir_funcao("**2"), "#3498db"),
                ("x³", lambda: self._inserir_funcao("**3"), "#3498db"),
                ("xʸ", lambda: self._inserir_texto("**"), "#3498db"),
                ("eˣ", lambda: self._funcao_math("exp"), "#3498db"),
                ("10ˣ", lambda: self._funcao_10x(), "#3498db"),
            ],
            [
                ("1/x", lambda: self._funcao_inverso(), "#3498db"),
                ("√", lambda: self._funcao_math("sqrt"), "#3498db"),
                ("∛", lambda: self._raiz_cubica(), "#3498db"),
                ("ʸ√x", lambda: self._inserir_texto("**(1/"), "#3498db"),
                ("ln", lambda: self._funcao_math("log"), "#3498db"),
            ],
            [
                ("log", lambda: self._funcao_math("log10"), "#3498db"),
                ("n!", lambda: self._funcao_fatorial(), "#3498db"),
                ("(", lambda: self._inserir_texto("("), "#7f8c8d"),
                (")", lambda: self._inserir_texto(")"), "#7f8c8d"),
                ("%", lambda: self._inserir_texto("/100"), "#7f8c8d"),
            ],
        ]

        # Configuração dos botões numéricos e operações básicas
        botoes_basicos = [
            [
                ("MC", self._memoria_limpar, "#9b59b6"),
                ("MR", self._memoria_recuperar, "#9b59b6"),
                ("M+", self._memoria_adicionar, "#9b59b6"),
                ("M-", self._memoria_subtrair, "#9b59b6"),
                ("C", self._limpar, "#e74c3c"),
            ],
            [
                ("7", lambda: self._inserir_texto("7"), "#34495e"),
                ("8", lambda: self._inserir_texto("8"), "#34495e"),
                ("9", lambda: self._inserir_texto("9"), "#34495e"),
                ("÷", lambda: self._inserir_texto("/"), "#e67e22"),
                ("⌫", self._apagar, "#e74c3c"),
            ],
            [
                ("4", lambda: self._inserir_texto("4"), "#34495e"),
                ("5", lambda: self._inserir_texto("5"), "#34495e"),
                ("6", lambda: self._inserir_texto("6"), "#34495e"),
                ("×", lambda: self._inserir_texto("*"), "#e67e22"),
                ("π", lambda: self._inserir_texto(str(math.pi)), "#3498db"),
            ],
            [
                ("1", lambda: self._inserir_texto("1"), "#34495e"),
                ("2", lambda: self._inserir_texto("2"), "#34495e"),
                ("3", lambda: self._inserir_texto("3"), "#34495e"),
                ("-", lambda: self._inserir_texto("-"), "#e67e22"),
                ("e", lambda: self._inserir_texto(str(math.e)), "#3498db"),
            ],
            [
                ("±", self._inverter_sinal, "#7f8c8d"),
                ("0", lambda: self._inserir_texto("0"), "#34495e"),
                (".", lambda: self._inserir_texto("."), "#34495e"),
                ("+", lambda: self._inserir_texto("+"), "#e67e22"),
                ("=", self._calcular, "#27ae60"),
            ],
        ]

        # Criar botões científicos
        for i, linha in enumerate(botoes_cientificos):
            for j, (texto, comando, cor) in enumerate(linha):
                btn = tk.Button(
                    frame_botoes,
                    text=texto,
                    font=("Arial", 12),
                    width=6,
                    height=2,
                    bg=cor,
                    fg="white",
                    activebackground=self._clarear_cor(cor),
                    activeforeground="white",
                    bd=0,
                    command=comando,
                )
                btn.grid(row=i, column=j, padx=2, pady=2)

        # Criar botões básicos
        for i, linha in enumerate(botoes_basicos):
            for j, (texto, comando, cor) in enumerate(linha):
                btn = tk.Button(
                    frame_botoes,
                    text=texto,
                    font=("Arial", 14, "bold") if texto == "=" else ("Arial", 14),
                    width=6,
                    height=2,
                    bg=cor,
                    fg="white",
                    activebackground=self._clarear_cor(cor),
                    activeforeground="white",
                    bd=0,
                    command=comando,
                )
                btn.grid(row=i + len(botoes_cientificos), column=j, padx=2, pady=2)

    def _clarear_cor(self, cor_hex):
        """Clareia uma cor hexadecimal."""
        # Converter hex para RGB
        r = int(cor_hex[1:3], 16)
        g = int(cor_hex[3:5], 16)
        b = int(cor_hex[5:7], 16)

        # Clarear
        fator = 1.2
        r = min(255, int(r * fator))
        g = min(255, int(g * fator))
        b = min(255, int(b * fator))

        return f"#{r:02x}{g:02x}{b:02x}"

    def _inserir_texto(self, texto):
        """Insere texto no display."""
        self.display.insert(tk.END, texto)

    def _inserir_funcao(self, funcao):
        """Insere uma função no final da expressão."""
        conteudo = self.display.get()
        self.display.delete(0, tk.END)
        self.display.insert(0, conteudo + funcao)

    def _limpar(self):
        """Limpa o display."""
        self.display.delete(0, tk.END)

    def _apagar(self):
        """Apaga o último caractere."""
        conteudo = self.display.get()
        self.display.delete(0, tk.END)
        self.display.insert(0, conteudo[:-1])

    def _calcular(self):
        """Calcula a expressão de forma segura."""
        try:
            expressao = self.display.get()

            # Verificar se a expressão está vazia
            if not expressao:
                return

            # Avaliar a expressão de forma segura
            resultado = self._avaliar_expressao_segura(expressao)

            # Formatar resultado
            if isinstance(resultado, float):
                # Remover zeros desnecessários
                if resultado == int(resultado):
                    resultado = int(resultado)
                else:
                    resultado = round(resultado, 10)

            self.display.delete(0, tk.END)
            self.display.insert(0, str(resultado))
        except ZeroDivisionError:
            messagebox.showerror("Erro", "Divisão por zero!")
            self._limpar()
        except SyntaxError:
            messagebox.showerror("Erro", "Expressão inválida!")
            self._limpar()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro no cálculo: {str(e)}")
            self._limpar()

    def _avaliar_expressao_segura(self, expressao):
        """
        Avalia uma expressão matemática de forma segura,
        sem usar eval() diretamente.
        """
        # Operadores permitidos
        operadores = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.USub: operator.neg,
            ast.UAdd: operator.pos,
        }

        def _avaliar_no(no, profundidade=0):
            """Avalia recursivamente os nós da AST."""
            # Limitar profundidade para prevenir expressões muito complexas
            if profundidade > 50:
                raise ValueError("Expressão muito complexa")

            if isinstance(no, ast.Constant):
                valor = no.value
                # Limitar valores de expoentes para prevenir problemas de performance
                if isinstance(valor, (int, float)) and abs(valor) > 1e100:
                    raise ValueError("Número muito grande")
                return valor
            elif isinstance(no, ast.BinOp):
                esquerda = _avaliar_no(no.left, profundidade + 1)
                direita = _avaliar_no(no.right, profundidade + 1)
                # Limitar expoentes para prevenir operações muito custosas
                if isinstance(no.op, ast.Pow):
                    if isinstance(direita, (int, float)) and abs(direita) > 1000:
                        raise ValueError("Expoente muito grande")
                return operadores[type(no.op)](esquerda, direita)
            elif isinstance(no, ast.UnaryOp):
                operando = _avaliar_no(no.operand, profundidade + 1)
                return operadores[type(no.op)](operando)
            elif isinstance(no, ast.Expression):
                return _avaliar_no(no.body, profundidade + 1)
            else:
                raise ValueError(f"Operação não suportada: {type(no).__name__}")

        # Validar caracteres permitidos na expressão (dígitos, ponto decimal, operadores, parênteses e espaços)
        padrao_valido = r'^[\d\+\-\*/\(\)\s\.]+$'
        if not re.match(padrao_valido, expressao):
            raise ValueError("Expressão contém caracteres inválidos")

        try:
            arvore = ast.parse(expressao, mode='eval')
            return _avaliar_no(arvore)
        except (SyntaxError, ValueError) as e:
            raise ValueError(f"Expressão inválida: {str(e)}")

    def _funcao_trig(self, funcao):
        """Aplica função trigonométrica."""
        try:
            valor_display = float(self.display.get())

            if self.segundo_nivel:
                # Funções inversas (asin, acos, atan)
                # Para asin e acos, o valor deve estar entre -1 e 1
                if funcao == "sin":
                    if abs(valor_display) > 1:
                        raise ValueError("asin requer valor entre -1 e 1")
                    resultado = math.asin(valor_display)
                elif funcao == "cos":
                    if abs(valor_display) > 1:
                        raise ValueError("acos requer valor entre -1 e 1")
                    resultado = math.acos(valor_display)
                elif funcao == "tan":
                    resultado = math.atan(valor_display)

                # Converter para graus se necessário
                if self.angulo_em_graus:
                    resultado = math.degrees(resultado)
            else:
                # Funções diretas (sin, cos, tan)
                # Converter para radianos se estiver em graus
                if self.angulo_em_graus:
                    valor_rad = math.radians(valor_display)
                else:
                    valor_rad = valor_display

                if funcao == "sin":
                    resultado = math.sin(valor_rad)
                elif funcao == "cos":
                    resultado = math.cos(valor_rad)
                elif funcao == "tan":
                    resultado = math.tan(valor_rad)

            self.display.delete(0, tk.END)
            self.display.insert(0, str(round(resultado, 10)))
        except ValueError as e:
            messagebox.showerror("Erro", f"Valor inválido: {str(e)}")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {str(e)}")

    def _funcao_math(self, funcao):
        """Aplica função matemática."""
        try:
            valor = float(self.display.get())

            if funcao == "sqrt":
                if valor < 0:
                    messagebox.showerror("Erro", "Raiz quadrada de número negativo!")
                    return
                resultado = math.sqrt(valor)
            elif funcao == "log":
                if valor <= 0:
                    messagebox.showerror("Erro", "Logaritmo de número não positivo!")
                    return
                resultado = math.log(valor)
            elif funcao == "log10":
                if valor <= 0:
                    messagebox.showerror("Erro", "Logaritmo de número não positivo!")
                    return
                resultado = math.log10(valor)
            elif funcao == "exp":
                resultado = math.exp(valor)
            else:
                resultado = valor

            self.display.delete(0, tk.END)
            self.display.insert(0, str(round(resultado, 10)))
        except ValueError as e:
            messagebox.showerror("Erro", f"Valor inválido: {str(e)}")
        except OverflowError:
            messagebox.showerror("Erro", "Resultado muito grande!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {str(e)}")

    def _funcao_10x(self):
        """Calcula 10 elevado a x."""
        try:
            valor = float(self.display.get())
            resultado = 10**valor
            self.display.delete(0, tk.END)
            self.display.insert(0, str(round(resultado, 10)))
        except OverflowError:
            messagebox.showerror("Erro", "Resultado muito grande!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {str(e)}")

    def _funcao_inverso(self):
        """Calcula 1/x."""
        try:
            valor = float(self.display.get())
            if valor == 0:
                messagebox.showerror("Erro", "Divisão por zero!")
                return
            resultado = 1 / valor
            self.display.delete(0, tk.END)
            self.display.insert(0, str(round(resultado, 10)))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {str(e)}")

    def _raiz_cubica(self):
        """Calcula a raiz cúbica."""
        try:
            valor = float(self.display.get())
            if valor < 0:
                resultado = -(abs(valor) ** (1 / 3))
            else:
                resultado = valor ** (1 / 3)
            self.display.delete(0, tk.END)
            self.display.insert(0, str(round(resultado, 10)))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {str(e)}")

    def _funcao_fatorial(self):
        """Calcula o fatorial."""
        try:
            valor = int(float(self.display.get()))
            if valor < 0:
                messagebox.showerror("Erro", "Fatorial de número negativo!")
                return
            if valor > 170:
                messagebox.showerror("Erro", "Número muito grande para fatorial!")
                return
            resultado = math.factorial(valor)
            self.display.delete(0, tk.END)
            self.display.insert(0, str(resultado))
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {str(e)}")

    def _inverter_sinal(self):
        """Inverte o sinal do número."""
        try:
            conteudo = self.display.get()
            if conteudo:
                if conteudo.startswith("-"):
                    self.display.delete(0, tk.END)
                    self.display.insert(0, conteudo[1:])
                else:
                    self.display.delete(0, tk.END)
                    self.display.insert(0, "-" + conteudo)
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {str(e)}")

    def _toggle_modo_angulo(self):
        """Alterna entre graus e radianos."""
        self.angulo_em_graus = not self.angulo_em_graus
        self.modo_label.config(text="DEG" if self.angulo_em_graus else "RAD")

    def _toggle_segundo_nivel(self):
        """Alterna o modo 2nd para funções inversas."""
        self.segundo_nivel = not self.segundo_nivel

    def _memoria_limpar(self):
        """Limpa a memória."""
        self.memoria = 0

    def _memoria_recuperar(self):
        """Recupera o valor da memória."""
        self.display.delete(0, tk.END)
        self.display.insert(0, str(self.memoria))

    def _memoria_adicionar(self):
        """Adiciona o valor atual à memória."""
        try:
            valor = float(self.display.get())
            self.memoria += valor
        except ValueError:
            messagebox.showerror("Erro", "Valor inválido para memória!")

    def _memoria_subtrair(self):
        """Subtrai o valor atual da memória."""
        try:
            valor = float(self.display.get())
            self.memoria -= valor
        except ValueError:
            messagebox.showerror("Erro", "Valor inválido para memória!")

    def _tecla_pressionada(self, evento):
        """Trata eventos de teclado especiais."""
        keysym = evento.keysym

        if keysym == "Return" or keysym == "KP_Enter":
            self._calcular()
        elif keysym == "Escape":
            self._limpar()
        # Caracteres numéricos, operadores e BackSpace são tratados pelo Entry


def main():
    """Função principal."""
    root = tk.Tk()
    CalculadoraCientifica(root)
    root.mainloop()


if __name__ == "__main__":
    main()
