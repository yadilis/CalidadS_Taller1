from abc import ABC, abstractmethod

class State(ABC):

    @abstractmethod
    def schedule_appointment(self):
        pass

    @abstractmethod
    def start_session(self):
        pass

    @abstractmethod
    def end_session(self):
        pass


class NoAppointmentState(State):
    def schedule_appointment(self):
        print("Cita programada con el psicólogo.")
        return AppointmentScheduledState()
    
    def start_session(self):
        print("Primero programa una cita.")
        return self
    
    def end_session(self):
        print("No hay sesión en curso.")
        return self

class AppointmentScheduledState(State):
    def schedule_appointment(self):
        print("Ya tienes una cita programada.")
        return self
    
    def start_session(self):
        print("La sesión ha comenzado.")
        return InSessionState()
    
    def end_session(self):
        print("Primero inicia la sesión.")
        return self

class InSessionState(State):
    def schedule_appointment(self):
        print("Ya estás en sesión.")
        return self
    
    def start_session(self):
        print("La sesión ya está en curso.")
        return self
    
    def end_session(self):
        print("La sesión ha finalizado.")
        return SessionFinishedState()

class SessionFinishedState(State):
    def schedule_appointment(self):
        print("Puedes programar otra cita.")
        return AppointmentScheduledState()
    
    def start_session(self):
        print("Primero programa una nueva cita.")
        return self
    
    def end_session(self):
        print("No hay sesión en curso.")
        return self

class PsychologyCenter:
    def __init__(self):
        self.state = NoAppointmentState()

    def schedule_appointment(self):
        self.state = self.state.schedule_appointment()
    
    def start_session(self):
        self.state = self.state.start_session()
    
    def end_session(self):
        self.state = self.state.end_session()


center = PsychologyCenter()

center.start_session()          
center.schedule_appointment()  
center.start_session()         
center.end_session()           
center.end_session()           
center.schedule_appointment()   
