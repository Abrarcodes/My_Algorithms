'''Selection sort it is'''

def highest_playled_song(songs):
    highest_song=songs[0]
    
    for song in songs:
        if song[1]>highest_song[1]:
            highest_song=song
    
    return highest_song        

def selection_sorted_songs(songs):
    sorted_songs=[]
    
    while songs:
        highest=highest_playled_song(songs)
        sorted_songs.append(highest)
        songs.remove(highest)
        
    return sorted_songs
        

songs = [
    ("Song A", 50),
    ("Song B", 10),
    ("Song C", 80),
    ("Song D", 25)
]


result = selection_sorted_songs(songs)
print(result)
