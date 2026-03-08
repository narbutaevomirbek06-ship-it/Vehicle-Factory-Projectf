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

class TV:
    def on(self):
        print("TV ON")
    def off(self):
        print("TV OFF")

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

class TVOnCommand(ICommand):
    def __init__(self, tv):
        self.tv = tv
    def execute(self):
        self.tv.on()
    def undo(self):
        self.tv.off()

class MacroCommand(ICommand):
    def __init__(self, commands):
        self.commands = commands
    def execute(self):
        for c in self.commands:
            c.execute()
    def undo(self):
        for c in reversed(self.commands):
            c.undo()

class RemoteControl:
    def __init__(self):
        self.commands = {}
        self.history = []
        self.redo_stack = []
    def set_command(self, slot, command):
        self.commands[slot] = command
    def press(self, slot):
        command = self.commands.get(slot)
        if command:
            command.execute()
            self.history.append(command)
        else:
            print("Empty slot")
    def undo(self):
        if self.history:
            c = self.history.pop()
            c.undo()
            self.redo_stack.append(c)
    def redo(self):
        if self.redo_stack:
            c = self.redo_stack.pop()
            c.execute()
            self.history.append(c)

class ReportGenerator(ABC):
    def generate(self):
        self.collect()
        self.format()
        self.header()
        self.body()
        if self.want_save():
            self.save()
    def collect(self):
        print("Collect data")
    @abstractmethod
    def format(self):
        pass
    @abstractmethod
    def header(self):
        pass
    @abstractmethod
    def body(self):
        pass
    def save(self):
        print("Save report")
    def want_save(self):
        a = input("Save report? yes/no: ")
        return a.lower()=="yes"

class PdfReport(ReportGenerator):
    def format(self):
        print("PDF format")
    def header(self):
        print("PDF header")
    def body(self):
        print("PDF body")

class ExcelReport(ReportGenerator):
    def format(self):
        print("Excel format")
    def header(self):
        print("Excel header")
    def body(self):
        print("Excel body")

class HtmlReport(ReportGenerator):
    def format(self):
        print("HTML format")
    def header(self):
        print("HTML header")
    def body(self):
        print("HTML body")

class IMediator:
    def send(self,message,user,channel):
        pass
    def add(self,user,channel):
        pass

class ChannelMediator(IMediator):
    def __init__(self):
        self.channels={}
    def add(self,user,channel):
        if channel not in self.channels:
            self.channels[channel]=[]
        self.channels[channel].append(user)
        user.mediator=self
        user.channel=channel
        for u in self.channels[channel]:
            u.receive(user.name+" joined", "System")
    def send(self,message,user,channel):
        if channel not in self.channels:
            print("Channel not found")
            return
        for u in self.channels[channel]:
            if u!=user:
                u.receive(message,user.name)

class User:
    def __init__(self,name):
        self.name=name
        self.mediator=None
        self.channel=None
    def send(self,message):
        self.mediator.send(message,self,self.channel)
    def receive(self,message,sender):
        print(sender+":",message)

light=Light()
tv=TV()

light_on=LightOnCommand(light)
tv_on=TVOnCommand(tv)

macro=MacroCommand([light_on,tv_on])

remote=RemoteControl()
remote.set_command(1,light_on)
remote.set_command(2,tv_on)
remote.set_command(3,macro)

remote.press(1)
remote.press(2)
remote.undo()
remote.redo()
remote.press(3)

pdf=PdfReport()
excel=ExcelReport()
html=HtmlReport()

pdf.generate()
excel.generate()
html.generate()

mediator=ChannelMediator()

u1=User("Alice")
u2=User("Bob")
u3=User("Charlie")

mediator.add(u1,"general")
mediator.add(u2,"general")
mediator.add(u3,"games")

u1.send("Hello")
u2.send("Hi")

mediator.add(u3,"general")
u3.send("I joined")