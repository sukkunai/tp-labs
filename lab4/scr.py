#Strategy
from abc import ABC, abstractmethod

class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: int):
        pass

class CardPayment(PaymentStrategy):
    def pay(self, amount: int):
        print(f"Оплата {amount} руб. банковской картой.")

class CryptoPayment(PaymentStrategy):
    def pay(self, amount: int):
        print(f"Оплата {amount} руб. криптовалютой.")
        
class ShoppingCart:
    def __init__(self, strategy: PaymentStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: PaymentStrategy):
        self._strategy = strategy

    def checkout(self, amount: int):
        print("Оформление заказа")
        self._strategy.pay(amount)

if __name__ == "__main__":
    cart = ShoppingCart(CardPayment())
    cart.checkout(1500) 
    
    cart.set_strategy(CryptoPayment())
    cart.checkout(500)  

#Responsibility chain
from abc import ABC, abstractmethod

class Validator(ABC):
    def __init__(self):
        self._next_validator = None

    def set_next(self, validator):
        self._next_validator = validator
        return validator

    def validate(self, data: dict) -> bool:
        if not self._check(data):
            return False
        if self._next_validator:
            return self._next_validator.validate(data)
        return True

    @abstractmethod
    def _check(self, data: dict) -> bool:
        pass

class NameValidator(Validator):
    def _check(self, data: dict) -> bool:
        if not data.get("name"):
            print("Ошибка: Имя не может быть пустым")
            return False
        print("Имя корректно")
        return True

class EmailValidator(Validator):
    def _check(self, data: dict) -> bool:
        if "@" not in data.get("email", ""):
            print("Ошибка: Некорректный email")
            return False
        print("Email корректен")
        return True

class PasswordValidator(Validator):
    def _check(self, data: dict) -> bool:
        if len(data.get("password", "")) < 8:
            print("Ошибка: Пароль должен быть не менее 8 символов")
            return False
        print("Пароль корректен")
        return True

if __name__ == "__main__":
    name_val = NameValidator()
    email_val = EmailValidator()
    pass_val = PasswordValidator()
    name_val.set_next(email_val).set_next(pass_val)

    print("Попытка 1")
    name_val.validate({"name": "", "email": "test@gmail.com", "password": "sukkunai123"})
    
    print("\nПопытка 2")
    name_val.validate({"name": "Олеся", "email": "testgmail.com", "password": "sukkunai123"})
    
    print("\nПопытка 3")
    name_val.validate({"name": "Олеся", "email": "test@gmail.com", "password": "12345"})
    
    print("\nПопытка 4")
    name_val.validate({"name": "Олеся", "email": "test@gmail.com", "password": "sukkunai123"})

#Iterator
class Room:
    def __init__(self, number, is_occupied):
        self.number = number
        self.is_occupied = is_occupied

    def __str__(self):
        status = "Занят" if self.is_occupied else "Свободен"
        return f"Номер {self.number} - {status}"

class RoomIterator:
    def __init__(self, rooms):
        self.rooms = rooms
        self.position = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.position < len(self.rooms):
            room = self.rooms[self.position]
            self.position += 1
            
            if not room.is_occupied:
                return room  
                
        raise StopIteration

class HotelRooms:
    def __init__(self):
        self.rooms = []

    def add_room(self, room):
        self.rooms.append(room)

    def __iter__(self):
        return RoomIterator(self.rooms)

if __name__ == "__main__":
    hotel = HotelRooms()
    hotel.add_room(Room(101, True))   
    hotel.add_room(Room(102, False))  
    hotel.add_room(Room(103, True))   
    hotel.add_room(Room(104, False))  

    print("Свободные номера:")
    for room in hotel:
        print(room)