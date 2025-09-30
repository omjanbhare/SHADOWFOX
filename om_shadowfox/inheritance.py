
class MobilePhone:
    def __init__(self, dual_sim, front_camera, rear_camera, ram, storage):
        self.screen_type = "Touch Screen"
        self.network_type = "4G/5G"
        self.dual_sim = dual_sim
        self.front_camera = front_camera
        self.rear_camera = rear_camera
        self.ram = ram
        self.storage = storage

    def make_call(self, number):
        print(f"Calling {number}...")

    def receive_call(self):
        print("Receiving a call...")

    def take_picture(self):
        print(f"Taking picture with {self.rear_camera} rear camera and {self.front_camera} front camera.")

class Apple(MobilePhone):
    def __init__(self, model, dual_sim, front_camera, rear_camera, ram, storage):
        super().__init__(dual_sim, front_camera, rear_camera, ram, storage)
        self.brand = "Apple"
        self.model = model

    def show_specs(self):
        print(f"\nApple {self.model} Specs:")
        print(f"  Screen: {self.screen_type}")
        print(f"  Network: {self.network_type}")
        print(f"  Dual SIM: {self.dual_sim}")
        print(f"  Front Camera: {self.front_camera}")
        print(f"  Rear Camera: {self.rear_camera}")
        print(f"  RAM: {self.ram}")
        print(f"  Storage: {self.storage}")

class Samsung(MobilePhone):
    def __init__(self, model, dual_sim, front_camera, rear_camera, ram, storage):
        super().__init__(dual_sim, front_camera, rear_camera, ram, storage)
        self.brand = "Samsung"
        self.model = model

    def show_specs(self):
        print(f"\nSamsung {self.model} Specs:")
        print(f"  Screen: {self.screen_type}")
        print(f"  Network: {self.network_type}")
        print(f"  Dual SIM: {self.dual_sim}")
        print(f"  Front Camera: {self.front_camera}")
        print(f"  Rear Camera: {self.rear_camera}")
        print(f"  RAM: {self.ram}")
        print(f"  Storage: {self.storage}")

iphone_13 = Apple("iPhone 13", dual_sim=False, front_camera="12MP", rear_camera="12MP", ram="4GB", storage="64GB")
iphone_14 = Apple("iPhone 14", dual_sim=True, front_camera="12MP", rear_camera="48MP", ram="4GB", storage="128GB")

galaxy_s21 = Samsung("Galaxy S21", dual_sim=True, front_camera="10MP", rear_camera="12MP", ram="8GB", storage="128GB")
galaxy_a52 = Samsung("Galaxy A52", dual_sim=True, front_camera="16MP", rear_camera="32MP", ram="6GB", storage="64GB")

iphone_13.show_specs()
iphone_14.show_specs()

galaxy_s21.show_specs()
galaxy_a52.show_specs()

iphone_13.make_call("123-456-7890")
galaxy_a52.take_picture()
