from abc import ABC, abstractmethod

# ИНТЕРФЕЙСЫ 

class Attacker(ABC):
    """интерфейс для объектов, способных атаковать"""
    @abstractmethod
    def attack(self, unit: 'Unit') -> None: pass

class Moveable(ABC):
    """интерфейс для объектов, способных перемещаться"""
    @abstractmethod
    def move(self, x: int, y: int) -> None: pass

# БАЗОВЫЕ КЛАССЫ 

class GameObject(ABC):
    """базовый класс для всех игровых объектов"""
    
    def __init__(self, id: int, name: str, x: int, y: int):
        self._id = id
        self._name = name
        self._x = x
        self._y = y

    def get_id(self) -> int: return self._id
    def get_name(self) -> str: return self._name
    def get_x(self) -> int: return self._x
    def get_y(self) -> int: return self._y


class Unit(GameObject, ABC):
    """базовый класс для юнитов"""
    
    def __init__(self, id: int, name: str, x: int, y: int, hp: float):
        super().__init__(id, name, x, y)
        self._hp = hp
        self._is_dead_reported = False

    def is_alive(self) -> bool: return self._hp > 0
    def get_hp(self) -> float: return self._hp

    def receive_damage(self, damage: float) -> None:
        if not self.is_alive():
            return
            
        self._hp -= damage
        if self._hp < 0:
            self._hp = 0
            
        print(f" -> {self.get_name()} получил {damage} урона. HP: {self._hp}")

        if self._hp == 0 and not self._is_dead_reported:
            print(f" -> {self.get_name()} погиб! ")
            self._is_dead_reported = True

class Building(GameObject, ABC):
    """базовый класс для построек"""
    
    def __init__(self, id: int, name: str, x: int, y: int):
        super().__init__(id, name, x, y)
        self._is_built = False

    def is_built(self) -> bool: return self._is_built
    
    def complete_construction(self):
        self._is_built = True
        print(f"{self.get_name()} построен!")


# КОНКРЕТНЫЕ КЛАССЫ 

class Archer(Unit, Attacker, Moveable):
    """лучник"""
    
    def __init__(self, id: int, name: str, x: int, y: int):
        super().__init__(id, name, x, y, hp=100.0)

    def attack(self, unit: Unit) -> None:
        if not unit.is_alive():
            print(f" Лучник {self.get_name()} пытается стрелять в {unit.get_name()}, но тот уже мертв.")
            return

        print(f" Лучник {self.get_name()} стреляет в {unit.get_name()}!")
        unit.receive_damage(25.0)

    def move(self, new_x: int, new_y: int) -> None:
        self._x = new_x
        self._y = new_y
        print(f" Лучник {self.get_name()} переместился на ({new_x}, {new_y})")


class Fort(Building, Attacker):
    """крепость"""
    
    def __init__(self, id: int, name: str, x: int, y: int):
        super().__init__(id, name, x, y)

    def attack(self, unit: Unit) -> None:
        if not self.is_built():
            return

        if not unit.is_alive():
            print(f"Крепость {self.get_name()} пытается стрелять по {unit.get_name()}, но тот уже мертв.")
            return

        print(f"Крепость {self.get_name()} стреляет из пушки по {unit.get_name()}!")
        unit.receive_damage(50.0)


class MobileHouse(Building, Moveable):
    """дом на колесах"""
    
    def __init__(self, id: int, name: str, x: int, y: int):
        super().__init__(id, name, x, y)

    def move(self, new_x: int, new_y: int) -> None:
        if not self.is_built():
            return
        
        self._x = new_x
        self._y = new_y
        print(f"Постройка {self.get_name()} переехала на ({new_x}, {new_y})")


#ДЕМОНСТРАЦИЯ РАБОТЫ
if __name__ == "__main__":
    our_archer = Archer(1, "Венти", 10, 10)
    our_fort = Fort(2, "Декарабиана", 0, 0)
    enemy_archer = Archer(3, "Хиличурл", 20, 20)
    house = MobileHouse(4, "Чайник", 5, 5)

    
    our_fort.attack(enemy_archer)
    our_fort.complete_construction()
    our_fort.attack(enemy_archer)
    enemy_archer.attack(our_archer)
    our_archer.attack(enemy_archer) 
    our_archer.attack(enemy_archer)
    our_archer.attack(enemy_archer)
    house.move(15, 15)
    house.complete_construction()
    house.move(15, 15)
  

