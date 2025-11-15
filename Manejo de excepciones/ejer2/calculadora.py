import tkinter as tk

class NumeroInvalidoException(Exception):
    def __init__(self, mensaje):
        super().__init__(mensaje)


class Calculadora:

    @staticmethod
    def sumar(a, b):
        return a + b

    @staticmethod
    def restar(a, b):
        return a - b

    @staticmethod
    def multiplicar(a, b):
        return a * b

    @staticmethod
    def dividir(a, b):
        if b == 0:
            raise ArithmeticError("No se puede dividir entre cero")
        return a / b

    @staticmethod
    def convertir(valor):
        try:
            return int(valor)
        except:
            raise NumeroInvalidoException("Valor invalido: " + str(valor))


class CalculadoraGUI:

    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Calculadora")

        self.entrada = tk.Entry(self.ventana, width=20, font=("Arial", 18))
        self.entrada.grid(row=0, column=0, columnspan=4)

        self.valor1 = None
        self.operacion = None

        botones = [
            ("1", 1, 0), ("2", 1, 1), ("3", 1, 2),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2),
            ("7", 3, 0), ("8", 3, 1), ("9", 3, 2),
            ("0", 4, 1),
        ]

        for (texto, fila, col) in botones:
            tk.Button(self.ventana, text=texto, width=5, height=2,
                      command=lambda n=texto: self.presionar_num(n)).grid(row=fila, column=col)

        tk.Button(self.ventana, text="+", width=5, height=2,
                  command=lambda: self.presionar_op("+")).grid(row=1, column=3)

        tk.Button(self.ventana, text="-", width=5, height=2,
                  command=lambda: self.presionar_op("-")).grid(row=2, column=3)

        tk.Button(self.ventana, text="*", width=5, height=2,
                  command=lambda: self.presionar_op("*")).grid(row=3, column=3)

        tk.Button(self.ventana, text="/", width=5, height=2,
                  command=lambda: self.presionar_op("/")).grid(row=4, column=3)

        tk.Button(self.ventana, text="=", width=5, height=2,
                  command=self.calcular).grid(row=4, column=2)

        tk.Button(self.ventana, text="C", width=5, height=2,
                  command=self.limpiar).grid(row=4, column=0)

    def presionar_num(self, n):
        actual = self.entrada.get()
        self.entrada.delete(0, tk.END)
        self.entrada.insert(0, actual + n)

    def presionar_op(self, op):
        try:
            self.valor1 = Calculadora.convertir(self.entrada.get())
            self.operacion = op
            self.entrada.delete(0, tk.END)
        except Exception as e:
            self.entrada.delete(0, tk.END)
            self.entrada.insert(0, str(e))

    def calcular(self):
        try:
            valor2 = Calculadora.convertir(self.entrada.get())

            if self.operacion == "+":
                resultado = Calculadora.sumar(self.valor1, valor2)
            elif self.operacion == "-":
                resultado = Calculadora.restar(self.valor1, valor2)
            elif self.operacion == "*":
                resultado = Calculadora.multiplicar(self.valor1, valor2)
            elif self.operacion == "/":
                resultado = Calculadora.dividir(self.valor1, valor2)
            else:
                resultado = "Error"

            self.entrada.delete(0, tk.END)
            self.entrada.insert(0, str(resultado))

        except Exception as e:
            self.entrada.delete(0, tk.END)
            self.entrada.insert(0, str(e))

    def limpiar(self):
        self.entrada.delete(0, tk.END)
        self.valor1 = None
        self.operacion = None


app = CalculadoraGUI()
app.ventana.mainloop()
