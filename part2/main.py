from modules.instruments import Guitar, Piano, Drum, Instrument
from modules.song import Song
from modules.playlist import Playlist
from modules.utils import print_section_separator

import json

csv_path = "data/songs.csv"
json_path = "data/songs.json"

# 2.1.3. Fonction à compléter après avoir compléter le code de modules/instruments.py.
#        Les instructions détaillées sont dans le fichier README.md.
def testInstruments():
  """Tester l'implementation de la classe 'Instrument'"""
  print_section_separator("Tests partie 2.1")
  
  # TODO: Instancier un objet de la classe Instrument.
  try:
    test_instrument = Instrument()

  except:
    print("Impossible d'instancier un Instrument.")

  # TODO: Instancier une Guitar du "fabricant-g", l'afficher, et appeler sa méthode play().
  test_guitare = Guitar('fabricant-g')
  print(test_guitare)
  print(test_guitare.play())

  # TODO: Instancier un Piano du "fabricant-p", l'afficher, et appeler sa méthode play().
  test_piano = Piano('fabricant-p')
  print(test_piano)
  print(test_piano.play())

  # TODO: Instancier un Drum du "fabricant-b", l'afficher, et appeler sa méthode play().
  test_batterie = Drum('fabricant-b')
  print(test_batterie)
  print(test_batterie.play())


# 2.2.6. Fonction à compléter après avoir compléter le code de modules/song.py.
#        Les instructions détaillées sont dans le fichier README.md.
def testSong():
  print_section_separator("Tests partie 2.2")

  # TODO: Instancier une Song appelée "Title", de l'artiste "Artist",
  #       sortie en 2024 et qui se joue avec une batterie du fabriquant "brand".
  #       Afficher l'instance créée.

  test_song1 = Song('Title', 'Artist', 2024, Drum('brand'))
  print(test_song1)

  # TODO: Instancier une Song à partir d'un dictionnaire/objet vide (i.e. {}).
  #       Afficher l'instance créée.

  try:
    test_song2 = Song.from_obj({})
    print(test_song2)
  
  except ValueError:
    print("ValueError, message: Impossible d'instancier une chanson depuis l'objet '{}'.")

  # TODO: Instancier une Song à partir de la 1ère chanson du fichier "data/songs.json"
  #       Afficher l'instance créée.

  with open('part2/data/songs.json', 'r') as file:
    data = json.load(file)
    first_song_data = data[0]
    
    test_song3 = Song.from_obj(first_song_data)
    print(test_song3)

  file.close()

# 2.3.6. Fonction à compléter après avoir compléter le code de modules/playlist.py.
#        Les instructions détaillées sont dans le fichier README.md.
def testPlaylist():
  print_section_separator("Tests partie 2.3")

  # TODO: Instancier une Playlist nommée "Playlist-csv" depuis le fichier CSV data/songs.csv.
  playlist_csv = Playlist.from_csv('Playlist-csv', 'part2/data/songs.csv')

  # TODO: Instancier une Playlist nommée "Playlist-json" depuis le fichier JSON data/songs.json.
  playlist_json = Playlist.from_json('Playlist-json', 'part2/data/songs.json')

  # TODO:Ajouter un dictionnaire/objet vide (i.e. {}) à la playlist "Playlist-json".
  try:
    playlist_json += {}

  except:
    print("TypeError, message: Impossible d'ajouter une chanson de type <class 'dict'>.")

  # TODO: Ajouter les chansons de la playlist "Playlist-json" à la playlist "Playlist-csv".
  for song in playlist_json:
    playlist_csv += song

  # TODO: Retirer la chanson intitulée "We Will Rock You" de la playlist "Playlist-csv".
  playlist_csv -= 'We Will Rock You'

  # TODO: Jouer toutes les chansons de la playlist "Playlist-json" en mode normal.
  playlist_json.play_all()

  #TODO: Jouer toutes les chansons de la playlist "Playlist-csv" en mode aléatoire.
  playlist_csv.play_all(rdm_mode=True)

if __name__ == "__main__":
  testInstruments()
  testSong()
  testPlaylist()
