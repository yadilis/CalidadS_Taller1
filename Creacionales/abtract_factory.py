from abc import ABC, abstractmethod


class MainDish(ABC):
    @abstractmethod
    def preparar(self):
        pass

class Dessert(ABC):
    @abstractmethod
    def preparar(self):
        pass


class Tacos(MainDish):
    def preparar(self):
        print("Preparando tacos al pastor")

class Churros(Dessert):
    def preparar(self):
        print("Preparando churros con chocolate")


class Enchiladas(MainDish):
    def preparar(self):
        print("Preparando enchiladas verdes")

class Flan(Dessert):
    def preparar(self):
        print("Preparando flan casero")



class MexicanCuisineFactory(ABC):
    @abstractmethod
    def create_main_dish(self) -> MainDish:
        pass

    @abstractmethod
    def create_dessert(self) -> Dessert:
        pass


class Option1Factory(MexicanCuisineFactory):
    def create_main_dish(self) -> MainDish:
        return Tacos()

    def create_dessert(self) -> Dessert:
        return Churros()

class Option2Factory(MexicanCuisineFactory):
    def create_main_dish(self) -> MainDish:
        return Enchiladas()

    def create_dessert(self) -> Dessert:
        return Flan()



def serve_mexican_meal(option: str):
    if option == "Option1":
        factory = Option1Factory()
    elif option == "Option2":
        factory = Option2Factory()
    else:
        raise ValueError(f"Opción no soportada: {option}")

    main = factory.create_main_dish()
    dessert = factory.create_dessert()

    main.preparar()
    dessert.preparar()



serve_mexican_meal("Option1") 