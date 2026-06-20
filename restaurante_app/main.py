from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


restaurante = Restaurante("Sabores del Ecuador")


producto1 = Producto("Ceviche", "Plato fuerte", 8.50)
producto2 = Producto("Limonada", "Bebida", 2.00)


cliente1 = Cliente("Carlos Pérez", "0998283772")
cliente2 = Cliente("María López", "0998686956")


restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)


restaurante.registrar_cliente(cliente1)
restaurante.registrar_cliente(cliente2)


print("RESTAURANTE:", restaurante.nombre)

print()

restaurante.mostrar_productos()

print()

restaurante.mostrar_clientes()