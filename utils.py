import os
import sys
import json

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)

    project_base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(project_base, relative_path)

def load_json_list(file):
    with open(file, "r", encoding="utf-8") as file:
        json_list = json.load(file)
    return json_list

settings = load_json_list("game/assets/settings.json")

if not settings:
    settings = {
        "width": 1000,
        "height": 720,
        "FPS": 60
    }

WIDTH = settings["width"]
HEIGHT = settings["height"]
FPS = settings["FPS"]
TILE_SIZE = 64
TILE_RES = 16
PIXEL_SIZE = TILE_SIZE // TILE_RES
COLORS = [
    (50, 0, 17),
    (95, 58, 96),
    (135, 102, 114),
    (183, 163, 157),
    (236, 232, 194),
    (109, 183, 195),
    (94, 128, 178),
    (98, 112, 87),
    (141, 162, 78),
    (210, 203, 62),
    (247, 213, 84),
    (232, 191, 146),
    (231, 140, 91),
    (198, 111, 94),
    (195, 56, 70),
    (147, 57, 66)
]