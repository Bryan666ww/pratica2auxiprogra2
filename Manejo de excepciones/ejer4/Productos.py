
class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

class ProductoNoEncontradoException(Exception):
    def __init__(self, codigo):
        self.codigo = codigo
        super().__init__("Producto con codigo", codigo, "no encontrado")

class StockInsuficienteException(Exception):
    def __init__(self, codigo, stock_actual, cantidad_solicitada):
        self.codigo = codigo
        self.stock_actual = stock_actual
        self.cantidad_solicitada = cantidad_solicitada
        super().__init__("Stock insuficiente para producto", codigo)

class Inventario:
    def __init__(self):
        self.productos = []
    
    def agregar_producto(self, producto):
        for prod in self.productos:
            if prod.codigo == producto.codigo:
                raise ValueError("El codigo", producto.codigo, "ya existe")
        
        if producto.precio < 0:
            raise ValueError("El precio no puede ser negativo")
        
        if producto.stock < 0:
            raise ValueError("El stock no puede ser negativo")
        
        self.productos.append(producto)
        print("Producto agregado:", producto.nombre)
    
    def buscar_producto(self, codigo):
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        raise ProductoNoEncontradoException(codigo)
    
    def vender_producto(self, codigo, cantidad):
        producto = self.buscar_producto(codigo)
        
        if producto.stock < cantidad:
            raise StockInsuficienteException(codigo, producto.stock, cantidad)
        
        producto.stock -= cantidad
        print("Vendido:", cantidad, "unidades de", producto.nombre)
        return producto.precio * cantidad
    
    def mostrar_inventario(self):
        print("Inventario:")
        for producto in self.productos:
            print(producto.codigo, "-", producto.nombre, "- Precio:", producto.precio, "- Stock:", producto.stock)

inventario = Inventario()

try:
    p1 = Producto("P001", "Laptop", 1200.0, 10)
    p2 = Producto("P002", "Mouse", 25.0, 50)
    
    inventario.agregar_producto(p1)
    inventario.agregar_producto(p2)
    
    inventario.mostrar_inventario()
    print()
    
    try:
        p3 = Producto("P001", "Tablet", 300.0, 5)
        inventario.agregar_producto(p3)
    except ValueError as e:
        print("Error al agregar:", e)
    
    try:
        producto = inventario.buscar_producto("P999")
    except ProductoNoEncontradoException as e:
        print("Error al buscar:", e)
    
    try:
        total = inventario.vender_producto("P001", 3)
        print("Total venta:", total)
    except (ProductoNoEncontradoException, StockInsuficienteException) as e:
        print("Error al vender:", e)
    
    try:
        inventario.vender_producto("P001", 20)
    except StockInsuficienteException as e:
        print("Error al vender:", e)
    
    print()
    inventario.mostrar_inventario()

except Exception as e:
    print("Error general:", e)