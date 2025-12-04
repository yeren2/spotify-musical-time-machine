from bs4 import BeautifulSoup
import requests
import spotipy
from spotipy.oauth2 import SpotifyOAuth

date = input("Hangi tarihe gitmek istersiniz? Lütfen YYYY-MM-DD formatında girin: ")
url="https://www.billboard.com/charts/hot-100/"
headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"}

Client_id="****"
Client_secret="****"
redirect_url="https://example.com/callback"

respond=requests.get(url,headers=headers)
text=respond.text

soup=BeautifulSoup(text,"html.parser")

song_tags = soup.select("li ul li h3")

song_titles = [tag.getText().strip() for tag in song_tags]

top_100_songs = song_titles[:100]

sp=spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id=Client_id,
        client_secret=Client_secret,
        redirect_uri=redirect_url,
        scope="playlist-modify-private",
        show_dialog=True,
        cache_path="token.txt",
        username="yeren"
    )
)
user_id=sp.current_user()["id"]
song_uris=[]
year=date.split("-")[0]

for song in top_100_songs:
    result = sp.search(q=f"track:{song} year:{year}", type="track")
    print(result)
    try:
        uri = result["tracks"]["items"][0]["uri"]
        song_uris.append(uri)
    except IndexError:
        print(f"{song} doesn't exist in Spotify. Skipped.")
playlist_name=f"{date} billboard top 100"
playlist=sp.user_playlist_create(user=user_id,name=playlist_name,public=False)
print(f"{playlist_name} adında playlist olusturuldu")

if song_uris:
    sp.playlist_add_items(playlist_id=playlist["id"], items=song_uris)
    print("Tüm şarkılar playlist'e başarıyla eklendi!")
else:
    print("Playlist'e eklenecek şarkı bulunamadı.")
