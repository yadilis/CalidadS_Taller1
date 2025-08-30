from abc import ABC, abstractmethod


class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass


class Patient:
    def __init__(self, name):
        self.name = name

    def schedule_appointment(self):
        print(f"Cita programada para {self.name}")

    def cancel_appointment(self):
        print(f"Cita cancelada para {self.name}")

    def start_session(self):
        print(f"Sesión iniciada para {self.name}")

    def end_session(self):
        print(f"Sesión finalizada para {self.name}")

class ScheduleAppointmentCommand(Command):
    def __init__(self, patient):
        self.patient = patient

    def execute(self):
        self.patient.schedule_appointment()

    def undo(self):
        self.patient.cancel_appointment()

class StartSessionCommand(Command):
    def __init__(self, patient):
        self.patient = patient

    def execute(self):
        self.patient.start_session()

    def undo(self):
        self.patient.end_session()

class EndSessionCommand(Command):
    def __init__(self, patient):
        self.patient = patient

    def execute(self):
        self.patient.end_session()

    def undo(self):
        self.patient.start_session()

class PsychologyCenter:
    def __init__(self):
        self.commands = []

    def add_command(self, command):
        print(f"Comando agregado: {command.__class__.__name__}")
        self.commands.append(command)

    def execute_commands(self):
        print("Ejecutando comandos...")
        for command in self.commands:
            command.execute()

    def undo_last_command(self):
        if self.commands:
            print("Deshaciendo último comando...")
            self.commands.pop().undo()
        else:
            print("No hay comandos para deshacer")

    def undo_all_commands(self):
        print("Deshaciendo todos los comandos...")
        while self.commands:
            self.commands.pop().undo()


yadira = Patient("Yadira")
center = PsychologyCenter()

center.add_command(ScheduleAppointmentCommand(yadira))
center.add_command(StartSessionCommand(yadira))
center.add_command(EndSessionCommand(yadira))

center.execute_commands()
center.undo_last_command()
center.undo_all_commands()
