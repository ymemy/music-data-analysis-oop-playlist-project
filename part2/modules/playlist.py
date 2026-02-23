from modules.song import Song
from typing import Iterator
import csv, json, random


class Playlist():
  def __init__(self, name: str, songs: list[Song]):
    """Initialise une 'Playlist' avec un nom et une liste de 'Song'."""

    if not name.startswith('Playlist-'):
      raise ValueError(f"Le titre doit commencer par 'Playlist-''")
    if not isinstance(songs, list):
      raise ValueError(f"Le paramètre song doit être une liste d'objets 'Song'.")

    self.__name = name 
    self.__songs = {song.title: song for song in songs} 

  @classmethod
  def from_csv(cls, name: str, csv_path: str):
    """Créer une instance de Playlist depuis un fichier CSV contenant les informations de chansons."""
    
    song_list = []
    with open(csv_path, 'r') as file:
      data = csv.DictReader(file)

      for line in data:
        song_list.append(Song.from_obj(line))

    return cls(name, song_list)

  @classmethod
  def from_json(cls, name: str, json_path: str):
    """Créer une instance de Playlist depuis un fichier JSON contenant les informations de chansons."""
    
    song_list = []
    with open(json_path, 'r') as file:
      data = json.load(file)

      for line in data:
        song_list.append(Song.from_obj(line))

    return cls(name, song_list)

  @property
  def name(self) -> str:
    """Retourne le nom de la 'Playlist' dans une string."""
    return self.__name

  @property
  def songs(self) -> dict[str, Song]:
    """Retourne les 'Song' de la 'Playlist' dans un dictionnaire."""
    return self.__songs

  @name.setter
  def name(self, name: str):
    """Utilise la valeur de name pour initialiser le nom de la playlist."""
    if not name.startswith('Playlist-'):
      raise ValueError(f"Le titre doit commencer par 'Playlist-''")
    self.__name = name

  @songs.setter
  def songs(self, songs: list[Song]):
    """Utilise la liste de songs pour initialiser les chansons de la playlist (contenues dans un dictionnaire)."""
    if not isinstance(songs, list):
      raise ValueError(f"Le paramètre song doit être une liste d'objets 'Song'.")
    self.__songs = {song.title: song for song in songs} 

  def __iter__(self) -> Iterator[Song]:
    """Permet l'iteration sur une 'Playlist'."""
    return iter(self.__songs.values())

  def __add__(self, song: Song):
    """Permet l'ajout d'une 'Song' a une 'Playlist' avec l'operateur '+'."""
    if isinstance(song, Song):
      self.__songs[song.title] = song
      return self

    else:
      raise TypeError(f"Impossible d'ajouter une chanson de type {type(song)}.")

  def __sub__(self, song_title: str):
    """Permet de retirer une chanson d'une 'Playlist' avec l'operateur '-'."""
    if song_title in self.__songs:
      del self.__songs[song_title]
    return self

  def play_all(self, rdm_mode: bool=False):
    """Simule le fait de jouer toutes les chansons de la 'Playlist' à partir de leur instrument 
    respectif par l'affichage d'un message. Le paramètre rdm_mode indique si on joue la playlist en mode aléatoire."""

    playback_mode = 'standard'
    if rdm_mode == True:
      playback_mode = 'aléatoire'

    print(f"Lecture de {self.__name} ({len(self.__songs)} chansons en mode {playback_mode})")

    song_lst = list(self.__songs.values())

    if rdm_mode:
      while song_lst:
        song = random.choice(list(song_lst))
        song.play()
        song_lst.remove(song)

    else:
      for song in song_lst:
        song.play()

