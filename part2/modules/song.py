import modules.instruments # used in from_obj() classmethod
from modules.instruments import Instrument
from datetime import datetime


class Song():
  max_len_str_attr = 25

  def __init__(self, title: str, artist: str, release_year: int, instrument: Instrument):
    if not 0 <= len(title) <= self.max_len_str_attr:
      raise ValueError(f"Le titre doit avoir entre 0 et {self.max_len_str_attr} caractères.")
    if not 0 <= len(artist) <= self.max_len_str_attr:
      raise ValueError(f"L'artiste doit avoir entre 0 et {self.max_len_str_attr} caractères.")
    if not 0 <= release_year <= datetime.now().year:
      raise ValueError("L'année de sortie doit être comprise entre 0 et l'année actuelle.")
    if not isinstance(instrument, Instrument):
      raise ValueError("L'instrument doit être une instance de la classe Instrument.")
    
    self.__title = title
    self.__artist = artist
    self.__release_year = release_year
    self.__instrument = instrument
  
  @classmethod
  def from_obj(cls, obj: dict):
    """Construit une instance de Song via un objet avec 
     les champs "title", "artist", "release_year", "instrument", "instrument_brand" """

    if not isinstance(obj, dict):
      raise ValueError("Le paramètre doit être un dictionnaire.")
     
    required_fields = ["title", "artist", "release_year", "instrument", "instrument_brand"]
     
    if not all(key in obj for key in required_fields):
      raise ValueError(f"Impossible d'instancier une chanson depuis l'objet '{obj}'.")
     
    # Extraire la valeur de chaque attribut de la chanson
    title = obj['title']
    artist = obj['artist']
    release_year = int(obj['release_year'])
    instrument_name = obj['instrument']
    instrument_brand = obj['instrument_brand']

    instrument_cls = getattr(modules.instruments, instrument_name) # Acceder au constructeur de l'Instrument desire
    instrument = instrument_cls(instrument_brand) # Creer une instance de l'instrument desire

    return cls(title, artist, release_year, instrument) # Creer une instance de Song
     
  @property
  def title(self) -> str:
    """Retourne le titre de la 'Song' dans une string."""
    return self.__title

  @property
  def artist(self) -> str:
    """Retourne l'artiste de la 'Song' dans une string."""
    return self.__artist

  @property
  def release_year(self) -> int:
    """Retourne l'année de sortie de la 'Song' dans un entier."""
    return self.__release_year

  @property
  def instrument(self) -> Instrument: 
    """Retourne l'instrument pour jouer la 'Song' dans une instance de 'Instrument'."""
    return self.__instrument

  @title.setter
  def title(self, title: str):
      """Utilise la valeur de title pour initialiser le titre."""
      if 0 <= len(title) <= self.max_len_str_attr:
        self.__title = title
      else:
        raise ValueError(f"Le titre doit avoir entre 0 et {self.max_len_str_attr} caractères.")
  
  @artist.setter
  def artist(self, artist: str):
    """Utilise la valeur de artist pour initialiser l'artiste."""
    if 0 <= len(artist) <= self.max_len_str_attr: 
      self.__artist = artist
    else:
      raise ValueError(f"L'artiste doit avoir entre 0 et {self.max_len_str_attr} caractères.")

  @release_year.setter
  def release_year(self, release_year: int):
    """Utilise la valeur de release_year pour initialiser l'année de sortie."""
    if 0 <= release_year <= datetime.now().year:
      self.__release_year = release_year
    else:
      raise ValueError("L'année de sortie doit être comprise entre 0 et l'année actuelle.")
    
  @instrument.setter
  def instrument(self, instrument: Instrument):
    """Utilise la valeur de instrument pour initialiser l'instrument."""
    if isinstance(instrument, Instrument):
      self.__instrument = instrument
    else:
      raise ValueError("L'instrument doit être une instance de la classe Instrument.")

  def __str__(self) -> str:
    """Fourni une implementation de l'instance 'Song' facilement lisible par un humain."""
    #return f'''Titre: {self.__title}\n Artiste: {self.__artist}\n Annee de sortie: {self.__release_year}\n Instrument: {self.__instrument}'''
    return f'''Titre: {self.title}\n Artiste: {self.artist}\n Annee de sortie: {self.release_year}\n Instrument: {self.instrument}'''

  def play(self):
    """Simule le fait de jourer une chanson a partir de son instrument de solo en affichant un message."""
    print(f"Joue {self.title:<{self.max_len_str_attr}} solo avec {self.instrument.play()}") # Par exemple si l'instrument est un Drum)