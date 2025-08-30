from abc import ABC, abstractmethod


class ItemTienda(ABC):
    @abstractmethod
    def mostrar(self, nivel=0):
        pass


class Producto(ItemTienda):
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def mostrar(self, nivel=0):
        print("  " * nivel + f"- {self.nombre}: ${self.precio:.2f}")


class Categoria(ItemTienda):
    def __init__(self, nombre):
        self.nombre = nombre
        self.items = []

    def agregar(self, componente):
        self.items.append(componente)

    def mostrar(self, nivel=0):
        print("  " * nivel + f"+ {self.nombre}")
        for item in self.items:
            item.mostrar(nivel + 1)




guppy = Producto("Guppy", 2.5)
betta = Producto("Betta", 4.0)
neon = Producto("Tetra Neón", 3.0)


anubia = Producto("Anubia", 5.0)
vallisneria = Producto("Vallisneria", 4.5)


acuario = Producto("Acuario 40L", 50.0)
filtro = Producto("Filtro de Agua", 20.0)
alimento = Producto("Alimento Premium", 6.5)


cat_peces = Categoria("Peces")
cat_plantas = Categoria("Plantas Acuáticas")
cat_accesorios = Categoria("Accesorios")


cat_peces.agregar(guppy)
cat_peces.agregar(betta)
cat_peces.agregar(neon)

cat_plantas.agregar(anubia)
cat_plantas.agregar(vallisneria)

cat_accesorios.agregar(acuario)
cat_accesorios.agregar(filtro)
cat_accesorios.agregar(alimento)


tienda = Categoria("Tienda de Peces - CROWNTAIL TOSCANO")
tienda.agregar(cat_peces)
tienda.agregar(cat_plantas)
tienda.agregar(cat_accesorios)


tienda.mostrar()
