class Phone:
    def __init__(self, model, battery):
        self.model = model
        self.__battery = battery

    def get_battery(self):
        return self.__battery

    def set_battery(self, new_battery):
        if 0 <= new_battery <= 100:
            self.__battery = new_battery
        else:
            print("Batareya xato")


p1 = Phone("iPhone 15", 90)

print(p1.get_battery())

p1.set_battery(70)
print(p1.get_battery())

p1.set_battery(150)
