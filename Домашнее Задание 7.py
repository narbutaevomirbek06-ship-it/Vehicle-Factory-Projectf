from abc import ABC, abstractmethod

class ICommand(ABC):
    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass


class Light:
    def on(self):
        print("Light ON")

    def off(self):
        print("Light OFF")


class Door:
    def open(self):
        print("Door OPEN")

    def close(self):
        print("Door CLOSE")


class Thermostat:
    def __init__(self):
        self.temperature = 20

    def increase(self):
        self.temperature += 1
        print("Temperature:", self.temperature)

    def decrease(self):
        self.temperature -= 1
        print("Temperature:", self.temperature)


class LightOnCommand(ICommand):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.on()

    def undo(self):
        self.light.off()


class LightOffCommand(ICommand):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.off()

    def undo(self):
        self.light.on()


class DoorOpenCommand(ICommand):
    def __init__(self, door):
        self.door = door

    def execute(self):
        self.door.open()

    def undo(self):
        self.door.close()


class DoorCloseCommand(ICommand):
    def __init__(self, door):
        self.door = door

    def execute(self):
        self.door.close()

    def undo(self):
        self.door.open()


class TempUpCommand(ICommand):
    def __init__(self, thermostat):
        self.thermostat = thermostat

    def execute(self):
        self.thermostat.increase()

    def undo(self):
        self.thermostat.decrease()


class TempDownCommand(ICommand):
    def __init__(self, thermostat):
        self.thermostat = thermostat

    def execute(self):
        self.thermostat.decrease()

    def undo(self):
        self.thermostat.increase()


class Invoker:
    def __init__(self):
        self.history = []

    def execute_command(self, command):
        command.execute()
        self.history.append(command)

    def undo(self):
        if self.history:
            command = self.history.pop()
            command.undo()
        else:
            print("No commands to undo")


class Beverage(ABC):
    def prepare_recipe(self):
        self.boil_water()
        self.brew()
        self.pour_in_cup()
        if self.customer_wants_condiments():
            self.add_condiments()

    def boil_water(self):
        print("Boiling water")

    def pour_in_cup(self):
        print("Pouring into cup")

    @abstractmethod
    def brew(self):
        pass

    @abstractmethod
    def add_condiments(self):
        pass

    def customer_wants_condiments(self):
        answer = input("Add condiments? yes/no: ").lower()
        return answer == "yes"


class Tea(Beverage):
    def brew(self):
        print("Steeping tea")

    def add_condiments(self):
        print("Adding lemon")


class Coffee(Beverage):
    def brew(self):
        print("Brewing coffee")

    def add_condiments(self):
        print("Adding sugar and milk")


class HotChocolate(Beverage):
    def brew(self):
        print("Mixing chocolate powder")

    def add_condiments(self):
        print("Adding marshmallows")


class IMediator:
    def send_message(self, message, user):
        pass

    def add_user(self, user):
        pass


class ChatRoom(IMediator):
    def __init__(self):
        self.users = []

    def add_user(self, user):
        self.users.append(user)
        user.mediator = self
        print(user.name, "joined chat")

    def send_message(self, message, sender):
        for user in self.users:
            if user != sender:
                user.receive(message, sender.name)


class User:
    def __init__(self, name):
        self.name = name
        self.mediator = None

    def send(self, message):
        if self.mediator:
            self.mediator.send_message(message, self)
        else:
            print("User not in chat")

    def receive(self, message, sender):
        print(sender + ":", message)


light = Light()
door = Door()
thermostat = Thermostat()

invoker = Invoker()

invoker.execute_command(LightOnCommand(light))
invoker.execute_command(DoorOpenCommand(door))
invoker.execute_command(TempUpCommand(thermostat))

invoker.undo()

tea = Tea()
coffee = Coffee()
chocolate = HotChocolate()

tea.prepare_recipe()
coffee.prepare_recipe()
chocolate.prepare_recipe()

chat = ChatRoom()

u1 = User("Alice")
u2 = User("Bob")
u3 = User("Charlie")

chat.add_user(u1)
chat.add_user(u2)
chat.add_user(u3)

u1.send("Hello everyone")
u2.send("Hi Alice")