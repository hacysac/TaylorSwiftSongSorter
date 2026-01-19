import os
import random

allSongs = []
songs = []
sort = []

clear = lambda: os.system('clear')

def binarySort(item, arr, low, high):

  print()

  mid = (int)((low + high) / 2)
  select = input("a) " + item + " OR " + "b) " + arr[mid] + ": ")

  while select != "a" and select != "b":
    print("Please pick avalid option.")
    select = input("a) " + item + " OR " + "b) " + arr[mid] + ": ")

  if select == "a":
    if len(arr[low:mid]) < 1:
      return mid
    return binarySort(item, arr, low, mid)
  elif select == "b":
    if len(arr[mid + 1:high]) < 1:
      return mid + 1
    return binarySort(item, arr, mid + 1, high)


choice = input(
    "Would you like to sort...\nAll Songs(1)\nAll Album Songs(2)\nSpecific Album(3)\nRandom # Of Songs(4)\nPick an option: "
)

while choice != "1" and choice != "2" and choice != "3" and choice != "4":
  print("Please pick a valid option\n")
  choice = input(
      "Would you like to sort...\nAll Songs(1)\nAll Album Songs(2)\nSpecific Album(3)\nRandom # Of Songs(4)\nPick an option: "
  )

if choice == "1":
  with os.scandir("albums/") as files:
    for album in files:
      with open("albums/" + album.name) as file:
        for line in file:
          allSongs.append(line[:-1])
  songs = allSongs
  
elif choice == "2":
  with os.scandir("albums/") as files:
    for album in files:
      with open("albums/" + album.name) as file:
        for line in file:
          allSongs.append(line[:-1])

  
elif choice == "3":
  album_choice = input(
      "\nWhich album would you like to sort...\nDebut(1)\nFearless(2)\nSpeak Now(3)\nRed(4)\n1989(5)\nreputation(6)\nLover(7)\nfolklore(8)\nevermore(9)\nMidnights(10)\n"
  )
  # check bad inputs
  if album_choice == "1":
    with open("albums/Debut.txt") as file:
      for line in file:
        allSongs.append(line[:-1])
    print("Taylor Swift")
  elif album_choice == "2":
    with open("albums/Fearless.txt") as file:
      for line in file:
        allSongs.append(line[:-1])
    print("Fearless")
  elif album_choice == "3":
    with open("albums/SpeakNow.txt") as file:
      for line in file:
        allSongs.append(line[:-1])
    print("Speak Now")
  elif album_choice == "4":
    with open("albums/Red.txt") as file:
      for line in file:
        allSongs.append(line[:-1])
    print("Red")
  elif album_choice == "5":
    with open("albums/1989.txt") as file:
      for line in file:
        allSongs.append(line[:-1])
    print("1989")
  elif album_choice == "6":
    with open("albums/Reputation.txt") as file:
      for line in file:
        allSongs.append(line[:-1])
    print("Reputation")
  elif album_choice == "7":
    with open("albums/Lover.txt") as file:
      for line in file:
        allSongs.append(line[:-1])
    print("Lover")
  elif album_choice == "8":
    with open("albums/Folklore.txt") as file:
      for line in file:
        allSongs.append(line[:-1])
    print("Folklore")
  elif album_choice == "9":
    with open("albums/Evermore.txt") as file:
      for line in file:
        allSongs.append(line[:-1])
    print("Evermore")
  elif album_choice == "10":
    with open("albums/Midnights.txt") as file:
      for line in file:
        allSongs.append(line[:-1])
    print("Midnights")
  songs = allSongs
    
elif choice == "4":
  with os.scandir("albums/") as files:
    for album in files:
      with open("albums/" + album.name) as file:
        for line in file:
          allSongs.append(line[:-1])
  number = input ("How many songs do you want to sort? ")
  for i in range((int)(number)):
    song = random.choice(allSongs)
    allSongs.remove(song)
    songs.append(song)

song = random.choice(songs)
songs.remove(song)
sort.append(song)
total = len(songs)

while len(songs) > 0:
  clear()
  percent = 100 - (int)((len(songs) / total) * 100)
  song = random.choice(songs)
  songs.remove(song)
  print(str(percent) + "% sorted")
  i = binarySort(song, sort, 0, len(sort))
  if i < 0:
    i = 0
  sort.insert(i, song)

clear()

print()
print("100% sorted")
print()
for i in range(len(sort)):
  print(str(i + 1) + ") " + sort[i])
print()
