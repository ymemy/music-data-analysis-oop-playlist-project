from abc import ABC, abstractmethod

INSTRUMENT_NAME_WIDTH = 16

class Instrument(ABC): # Rendre la classe abstraite pour qu'elle ne puisse pas être instanciée.
  """Objet englobant les caractéristiques communes d'un instrument. Les classes enfants 'Guitar',
  'Piano' et 'Drum' héritent de cette classe."""

  def __init__(self, brand: str):
    self._brand = brand # Contient le fabriquant de l'instrument dans une string

  def __repr__(self) -> str:
    return f"{self.__class__.__name__}(brand='{self._brand}')"
  
  @abstractmethod
  def play(self):
    pass


class Guitar(Instrument):
  """Objet représentant une guitare héritant les caractéristiques de la classe 'Instrument'."""

  def __init__(self, brand: str):
    super().__init__(brand) # Déléguer la création de l'instance au constructeur de la classe parent (Instrument)

  def __repr__(self) -> str:
    return super().__repr__()

  def play(self) -> str:
    return f"{'*** guitare ***':<{INSTRUMENT_NAME_WIDTH}} du fabricant {self._brand}"


class Piano(Instrument):
  """Objet représentant un piano héritant les caractéristiques de la classe 'Instrument'."""

  def __init__(self, brand: str):
    super().__init__(brand)
  
  def __repr__(self) -> str:
    return super().__repr__()

  def play(self) -> str:
    return f"{'*** piano ***':<{INSTRUMENT_NAME_WIDTH}} du fabricant {self._brand}"
  

class Drum(Instrument):
  """Objet représentant une batterie héritant les caractéristiques de la classe 'Instrument'."""
  
  def __init__(self, brand: str):
    super().__init__(brand)

  def __repr__(self) -> str:
    return super().__repr__()

  def play(self) -> str:
    return f"{'*** batterie ***':<{INSTRUMENT_NAME_WIDTH}} du fabricant {self._brand}"
