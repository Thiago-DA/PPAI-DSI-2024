from typing import Type
from abc import ABC, ABCMeta, abstractmethod
from Interfaces.Iiterador import Iiterador

class Iiterable(ABC, metaclass=ABCMeta):
    @classmethod
    def __subclasshook__(cls, subclass):
        return (hasattr(subclass, 'creariterador') and 
            callable(subclass.creariterador))
    
    @abstractmethod
    def crearIterador(self, elementos) -> Iiterador|None:
        raise NotImplementedError

