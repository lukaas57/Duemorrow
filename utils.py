import os
import sys

WIDTH = 1000
HEIGHT = 720
FPS = 75
TILE_SIZE = 64
TILE_RES = 16
PIXEL_SIZE = TILE_SIZE // 8

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)

    project_base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(project_base, relative_path)
