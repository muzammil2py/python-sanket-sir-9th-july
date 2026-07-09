from pytubefix import YouTube

url=""

YouTube(url).streams.first().download()