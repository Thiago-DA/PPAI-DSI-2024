import abc

class Iiterador(metaclass=abc.ABCMeta):
    @classmethod
    def __subclasshook__(cls, subclass):
        return (
            hasattr(subclass, 'Primero') and
            callable(subclass.load_data_source) and
            hasattr(subclass, 'Siguiente') and
            callable(subclass.load_data_source) and
            hasattr(subclass, 'HaTerminado') and
            callable(subclass.load_data_source) and
            hasattr(subclass, 'Actual') and
            callable(subclass.load_data_source)
        )

    @abc.abstractmethod
    def Primero(self):
        pass
    @abc.abstractmethod
    def Siguiente(self):
        pass
    @abc.abstractmethod    
    def HaTerminado(self) -> bool:
        pass
    @abc.abstractmethod
    def Actual(self) -> object:
        pass
    
