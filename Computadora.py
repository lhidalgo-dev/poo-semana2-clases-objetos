class Computadora:
    def __init__(self, marca, procesador, ram_gb):
        self.marca = marca         
        self.procesador = procesador 
        self.ram_gb = ram_gb    

    def mostrar_info(self):
        print(f"Marca: {self.marca} | Procesador: {self.procesador} | RAM: {self.ram_gb} GB")

    def verificar_ram(self, requerida):
        if self.ram_gb >= requerida:
            print(f"{self.marca}: RAM suficiente para la tarea.")
        else:
            print(f"{self.marca}: RAM insuficiente para la tarea.")


pc1 = Computadora("Dell", "Intel Core i7", 16)
pc2 = Computadora("Lenovo", "AMD Ryzen 5", 8)

pc1.mostrar_info()
pc2.mostrar_info()

pc1.verificar_ram(12)
pc2.verificar_ram(12)
