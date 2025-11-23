from abc import ABC, abstractmethod

class ReglaValidacion(ABC):

    @abstractmethod
    def validar(self, contrasena: str, usuario: str = "") -> bool:
        pass

    @abstractmethod
    def mensaje_error(self) -> str:
        pass
