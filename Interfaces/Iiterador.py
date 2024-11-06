import abc

class Iiterador(metaclass=abc.ABCMeta):
    @classmethod
    def __subclasshook__(cls, subclass):
        return (hasattr(subclass, 'Primero', 'Siguiente',
                'HaTerminado','Actual') and 
            callable(subclass.load_data_source))   
    @abstractmethod
    def Primero(self):
        pass
    @abstractmethod
    def Siguiente(self):
        pass
    @abstractmethod    
    def HaTerminado(self) -> bool:
        pass
    @abstractmethod
    def Actual(self) -> object:
        pass
    