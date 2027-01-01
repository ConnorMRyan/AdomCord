import time
import os
from pathlib import Path

import pytesseract
import win32gui
from PIL import ImageGrab


pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract'

HERE = Path(__file__).resolve().parent
ROW_DIR = HERE / 'ScreenShot2'
FONT_DIR = HERE / 'Courier'


def take_screen(windows_rect):
    # Leave out the title bar and window border
    ss_reg = (windows_rect[0] + 4, windows_rect[1] + 26, windows_rect[2] - 3, windows_rect[3] - 4)
    frame = ImageGrab.grab(ss_reg)
    slice_image(frame)
    text = pytesseract.image_to_string(frame)
    print(f'{text}')


def slice_font(image):
    """Cut a Courier character sheet into one image per character. Not used yet."""
    FONT_DIR.mkdir(exist_ok=True)
    slice_height = 86
    slice_width = 58
    for row in range(15):
        for col in range(32):
            x_org = (col * slice_width) + 2 * col
            y_org = (row * slice_height) + 2 * row
            box = (x_org, y_org, x_org + slice_width, y_org + slice_height)
            image.crop(box).save(FONT_DIR / f'img{row}_{col}.png')


def slice_image(image):
    """Save each of the screen's 25 text rows as its own image."""
    ROW_DIR.mkdir(exist_ok=True)
    slice_height = 20
    for row in range(25):
        y_org = row * slice_height
        box = (0, y_org, 960, y_org + slice_height)
        image.crop(box).save(ROW_DIR / f'img{row}.png')


def get_hwnd(window_title):
    return win32gui.FindWindow(None, window_title)


if __name__ == '__main__':
    window_name = "ADOM (version 3.3.3) - © 1994-2019 by Thomas Biskup"
    hwnd = get_hwnd(window_name)
    window_rect = win32gui.GetWindowRect(hwnd)
    while True:
        time.sleep(2)
        os.system('cls')
        take_screen(window_rect)
