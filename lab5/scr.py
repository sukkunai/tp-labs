#Proxy
class Translator:
    def translate(self, word):
        pass

class OnlineTranslator(Translator):
    def translate(self, word):
        print(f"Запрос к google для слова '{word}'")
        return word

class CachedTranslatorProxy(Translator):
    def __init__(self):
        self._real_translator = OnlineTranslator()
        self._cache = {}

    def translate(self, word):
        if word in self._cache:
            print(f"Перевод для '{word}' из памяти")
            return self._cache[word]
        
        result = self._real_translator.translate(word)
        self._cache[word] = result
        return result

if __name__ == "__main__":
    translator = CachedTranslatorProxy()
    
    print("Первый запрос слова 'apple':")
    translator.translate("apple")
    
    print("\nВторой запрос слова 'apple':")
    translator.translate("apple")


#Adapter
class EuroPlug:
    def connect_euro(self):
        print("Ноутбук подключен через евровилку.")

class AmericanSocket:
    def connect_american(self):
        print("Вилка подключена к американской розетке.")

class PlugAdapter(EuroPlug):
    def __init__(self, american_socket: AmericanSocket):
        self.socket = american_socket

    def connect_euro(self):
        print("Используется переходник.")
        self.socket.connect_american()

if __name__ == "__main__":
    wall_socket = AmericanSocket()
    
    laptop_plug = PlugAdapter(wall_socket)
    laptop_plug.connect_euro()

#Bridge
class Supplement:
    def add(self):
        pass

class Milk(Supplement):
    def add(self):
        return "с молоком"

class Syrup(Supplement):
    def add(self):
        return "с сиропом"

class Coffee:
    def __init__(self, supplement: Supplement):
        self.supplement = supplement

    def prepare(self):
        pass

class SmallCoffee(Coffee):
    def prepare(self):
        print(f"Готовим маленький кофе {self.supplement.add()}.")

class LargeCoffee(Coffee):
    def prepare(self):
        print(f"Готовим большой кофе {self.supplement.add()}.")

if __name__ == "__main__":
    small_milk = SmallCoffee(Milk())
    small_milk.prepare()

    large_syrup = LargeCoffee(Syrup())
    large_syrup.prepare()