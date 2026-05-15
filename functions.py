import webbrowser
import os
import json


def open_brawser():

    print("Выполняю: Открываю браузер...")
    webbrowser.open("https://google.com")

def open_github():

    print("Выполняю: Открываю github...")
    webbrowser.open("https://github.com")

def open_youtube():

    print("Выполняю: Открываю youtube...")
    webbrowser.open("https://youtube.com")

def google_it(request: str):

    search_query = request.replace("найди", "").strip()
    print(f"Ищу в Google: {search_query}")
    webbrowser.open(f"https://google.com/search?q={search_query}")

def calculate():

    os.system("win32calc")