import abc
from Interfaces.Iiterador import Iiterador

class Iiterable(metaclass=abc.ABCMeta):
    @classmethod
    def __subclasshook__(cls, subclass):
        return (hasattr(subclass, 'creariterador') and 
            callable(subclass.load_data_source))
    
    @abc.abstractmethod
    def creariterador(elementos:[]) -> Iiterador:
        pass

