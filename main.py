from src import ui as ui
import json
import os

filename = "data.json"
task = []

if not os.path.isfile(filename):
    open(filename, "w")

def main(filename):
    while True:
        ui.menu()
        ui.user_choice(filename)

if __name__ == "__main__":
    main(filename)