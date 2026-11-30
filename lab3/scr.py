#Singleton

class Inventory:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            inv = super().__new__(cls)
            inv.items = []
            cls._instance = inv
        return cls._instance


i1 = Inventory()
i2 = Inventory()

i1.items.append("Лук")
i1.items.append("Алмазы")

print(f"i1 is i2: {i1 is i2}")
print(f"Предметы: {i2.items}") 

#Factory method

from abc import ABC, abstractmethod

class Transport(ABC):
    @abstractmethod
    def deliver(self):
        pass

class Truck(Transport):
    def deliver(self):
        return "Доставка по земле в коробке (Фура)"

class Ship(Transport):
    def deliver(self):
        return "Доставка по морю в контейнере (Корабль)"

class Plane(Transport):
    def deliver(self):
        return "Доставка по воздуху в авиакарго (Самолeт)"

class Logistics(ABC):
    
    @abstractmethod
    def create_transport(self) -> Transport:
        pass

    def plan_delivery(self):
        transport = self.create_transport()
        return transport.deliver()


class RoadLogistics(Logistics):
    def create_transport(self) -> Transport:
        return Truck()

class SeaLogistics(Logistics):
    def create_transport(self) -> Transport:
        return Ship()

class AirLogistics(Logistics):
    def create_transport(self) -> Transport:
        return Plane()


print("Заказ 1: Доставка по суше")

road_logistics = RoadLogistics()
print(road_logistics.plan_delivery())

print("\nЗаказ 2: Доставка по морю")
sea_logistics = SeaLogistics()
print(sea_logistics.plan_delivery())

print("\nЗаказ 3: Доставка по воздуху")
air_logistics = AirLogistics()
print(air_logistics.plan_delivery())

#Abstract factory

from abc import ABC, abstractmethod

class CPU(ABC):
    @abstractmethod
    def get_info(self):
        pass

class GPU(ABC):
    @abstractmethod
    def get_info(self):
        pass

class GamingCPU(CPU):
    def get_info(self):
        return "Процессор Intel Core i9"

class GamingGPU(GPU):
    def get_info(self):
        return "Видеокарта RTX 4090"

class OfficeCPU(CPU):
    def get_info(self):
        return "Процессор Intel Core i3"

class OfficeGPU(GPU):
    def get_info(self):
        return "Встроенная графика Intel UHD"

class PCFactory(ABC):
    @abstractmethod
    def create_cpu(self) -> CPU:
        pass

    @abstractmethod
    def create_gpu(self) -> GPU:
        pass

class GamingPCFactory(PCFactory):
    def create_cpu(self) -> CPU:
        return GamingCPU()
    
    def create_gpu(self) -> GPU:
        return GamingGPU()

class OfficePCFactory(PCFactory):
    def create_cpu(self) -> CPU:
        return OfficeCPU()
    
    def create_gpu(self) -> GPU:
        return OfficeGPU()


def assemble_pc(factory: PCFactory, pc_name: str):
    print(f"Сборка: {pc_name}")
    cpu = factory.create_cpu()
    gpu = factory.create_gpu()
    
    print(f"Установлен: {cpu.get_info()}")
    print(f"Установлена: {gpu.get_info()}")
    print()


gaming_factory = GamingPCFactory()
assemble_pc(gaming_factory, "Игровое место")

office_factory = OfficePCFactory()
assemble_pc(office_factory, "Рабочее место")

#Builder

class Burger:
    def __init__(self, bun, sauce, toppings):
        self.bun = bun
        self.sauce = sauce
        self.toppings = toppings  

    def show(self):
        print(f"{self.__class__.__name__}")
        print(f"Булочка: {self.bun}")
        print(f"Соус: {self.sauce}")
        print(f"Начинка: {', '.join(self.toppings)}")
        print()


class BurgerBuilder:
    def __init__(self, bun, sauce):
        self.bun = bun
        self.sauce = sauce
        self.toppings = []

    def add(self, topping):
        self.toppings.append(topping)
        return self

    def build(self):
        return Burger(self.bun, self.sauce, tuple(self.toppings))


def make_cheeseburger(builder):
    return (builder
            .add("Говяжья котлета")
            .add("Сыр Чеддер")
            .add("Маринованные огурцы")
            .add("Лук")
            .build())


def make_chickenburger(builder):
    return (builder
            .add("Куриная котлета")
            .add("Салат Айсберг")
            .build())



cheeseburger = make_cheeseburger(BurgerBuilder("Пшеничная булочка", "Кетчуп"))
cheeseburger.show()

chickenburger = make_chickenburger(BurgerBuilder("Булочка с кунжутом", "Майонезный"))
chickenburger.show()