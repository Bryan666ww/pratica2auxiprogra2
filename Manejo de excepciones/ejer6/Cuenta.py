class FondosInsuficientesException(Exception):
    def __init__(self, saldo_actual, monto_solicitado):
        self.saldo_actual = saldo_actual
        self.monto_solicitado = monto_solicitado
        super().__init__("Fondos insuficientes")

class CuentaBancaria:
    def __init__(self, numeroCuenta, titular, saldo):
        self.numeroCuenta = numeroCuenta
        self.titular = titular
        self.saldo = saldo
    
    def depositar(self, monto):
        if monto <= 0:
            raise ValueError("El monto debe ser positivo")
        self.saldo += monto
        print("Depositado:", monto)
    
    def retirar(self, monto):
        if monto > self.saldo:
            raise FondosInsuficientesException(self.saldo, monto)
        self.saldo -= monto
        print("Retirado:", monto)
    
    def mostrar_info(self):
        print("Cuenta:", self.numeroCuenta)
        print("Titular:", self.titular)
        print("Saldo:", self.saldo)


print("SISTEMA BANCARIO")
print()


cuenta = CuentaBancaria("12345", "Juan Perez", 1000)
print("Cuenta creada:")
cuenta.mostrar_info()
print()

try:
    print("Deposito de 500:")
    cuenta.depositar(500)
    cuenta.mostrar_info()
except ValueError as e:
    print("Error en deposito:", e)
print()

try:
    print("Deposito de -100:")
    cuenta.depositar(-100)
    cuenta.mostrar_info()
except ValueError as e:
    print("Error en deposito:", e)
print()

try:
    print("Retiro de 300:")
    cuenta.retirar(300)
    cuenta.mostrar_info()
except FondosInsuficientesException as e:
    print("Error en retiro:", e)
print()

try:
    print("Retiro de 2000:")
    cuenta.retirar(2000)
    cuenta.mostrar_info()
except FondosInsuficientesException as e:
    print("Error en retiro:", e, "- Saldo actual:", e.saldo_actual, "Monto solicitado:", e.monto_solicitado)
print()

print("Estado final de la cuenta:")
cuenta.mostrar_info()