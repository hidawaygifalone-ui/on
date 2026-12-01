import os
import sys
import time
import random

try:
    from colorama import init, Fore, Style
    init()
except ImportError:
    print("[-] Library 'colorama' belum diinstall. Jalankan: pip install colorama")
    sys.exit()

# --- Warna 24-bit (truecolor) ---
def rgb(r, g, b):
    return f"\033[38;2;{r};{g};{b}m"

C_ORANGE    = rgb(255, 140, 0)
C_LIGHTBLUE = rgb(100, 200, 255)
C_RED       = rgb(255, 60, 60)
C_WHITE     = rgb(255, 255, 255)
C_YELLOW    = rgb(255, 255, 0)
C_GREEN     = rgb(80, 255, 120)
C_CYAN      = rgb(0, 255, 255)
C_RESET     = "\033[0m"

def hsv_to_rgb(h, s, v):
    c = v * s
    x = c * (1 - abs((h / 60) % 2 - 1))
    m = v - c
    if   h < 60:  r, g, b = c, x, 0
    elif h < 120: r, g, b = x, c, 0
    elif h < 180: r, g, b = 0, c, x
    elif h < 240: r, g, b = 0, x, c
    elif h < 300: r, g, b = x, 0, c
    else:         r, g, b = c, 0, x
    return int((r+m)*255), int((g+m)*255), int((b+m)*255)

def lolcat(text):
    result = ""
    n = len(text)
    for i, ch in enumerate(text):
        if ch == "\n":
            result += ch
            continue
        hue = (i * 360 / max(n, 1)) % 360
        r, g, b = hsv_to_rgb(hue, 1.0, 1.0)
        result += f"\033[38;2;{r};{g};{b}m{ch}"
    return result + C_RESET

# ASCII Art asli kamu (TIDAK DIUBAH)
ASCII_ART = """
⠀⠀⠀⠀⠘⢌⢆⢡⠀⢡⠀⠀⠀⠀⢸⠀⢸⠀⠀⠀⠰⡘⣅⡆⢡⢸⠸⣰⠀⠇⠈⠜⡌⠊⢆⠀⠀⠀⡆⠇⢠⠃⠈⡄⠁⡇⠇⢱⢸⡀⡆⡅⢈⢠⠃⠎⢰⢙⡜⢡⠊⢠⡸⠀⠀⠀⠀⠀⠀⣠⠞⣡⠚⠀⠀⡠⠀⠡
⠀⠀⠀⠀⠀⠈⢎⠖⡄⠀⡆⠀⠀⠀⠀⡇⠸⡄⠀⠀⠀⢣⢱⠸⢰⠀⡇⠋⣆⠱⡀⠰⠘⡘⡌⠆⠀⠀⠁⢰⣹⢸⠀⡇⠀⡆⡇⢸⢸⢁⠄⡇⢸⡌⡸⠠⢣⡏⢠⠃⠀⡄⠃⠀⠀⠀⠀⠀⡔⡡⠊⢸⠀⡠⢊⠄⠊⡠
⠀⠀⠀⠀⠀⠀⠈⠶⡱⡀⠸⡀⠀⠀⠀⢹⠀⢧⠀⠀⠀⠀⡎⡇⢟⢿⠁⠀⠘⡄⠱⡀⢣⠁⢰⢘⠀⠀⢸⠸⡅⡎⢠⠁⣄⢣⠁⡎⣸⢸⢀⠀⣾⢠⡧⡱⡻⠀⡎⠀⡰⠘⠀⠀⠀⠀⢀⠞⡜⠀⠀⣰⠋⠰⠃⠤⢊⡠
⡱⡀⠀⠀⠀⠀⠀⢠⢣⢃⠀⢃⠀⠀⠀⠀⡆⠈⡆⠀⠀⠀⢁⡾⡘⢸⠀⠀⢸⠘⢄⢡⡈⡴⠈⡦⠀⠀⡀⢸⣰⢹⠈⢰⡌⠎⠰⢡⡓⡎⡨⢰⠹⢸⠔⢀⠇⠸⠀⠠⢁⠃⠀⠀⠀⠀⠎⡜⠀⢀⠔⣡⢊⠴⠋⠴⠋⠀
⡑⡜⢄⠀⠀⠀⠀⠈⡜⡌⡀⠘⡀⠀⠀⠀⡹⡄⠘⢄⠀⠀⠠⢃⠇⡎⡄⠀⠈⢢⠈⡆⢣⢟⠀⡗⠀⠀⡇⢸⡍⣎⢂⡟⡌⢀⠆⣮⠣⢠⠃⡧⡇⡏⠀⡜⠀⡆⠠⢣⠃⠀⠀⠀⠀⡸⡸⠀⢠⠎⠜⡸⢋⡠⠊⠀⠀⠀
⡌⢎⢦⠢⡀⠀⠀⠀⢱⢁⢳⠀⠣⡀⠀⠀⢰⢹⢆⠈⢲⡄⢠⢸⠘⢱⡘⣣⠀⠀⢣⠠⣨⢘⢰⢈⠀⠀⠁⡄⡾⡌⠸⡰⢠⠎⣔⢃⠆⠎⣰⢡⡇⣇⠞⢀⠞⡐⡡⠃⠀⠀⠀⠀⢰⠃⠃⢀⢂⣎⢊⣴⠃⠀⠀⢀⠤⠚
⠈⡌⢆⠑⢌⠢⡀⠀⠀⠣⢌⣆⠀⠑⡄⠀⠀⢣⢂⢷⡘⠘⣤⡈⡆⡌⡷⠈⠣⡀⣸⠀⢸⢘⡎⡀⠀⢠⠀⠇⣽⠀⡇⡧⠆⡜⣆⢎⠰⢠⡏⢣⢁⠁⡠⢃⢎⠌⠀⠀⠀⠀⠀⠀⡎⡸⢀⠎⡜⣡⠂⡘⡀⢀⡔⠁⢀⡤
⠀⠈⢆⢢⡀⠑⢌⠒⢄⠀⢎⢎⢆⠀⠈⢯⢂⠀⠣⠪⣏⠢⡀⢣⢡⣰⡘⣧⣠⣹⡇⠉⢹⠰⢡⠉⠉⠉⠼⢠⠭⠮⠭⡝⢰⡝⡀⢸⠣⢎⡧⢋⣩⢌⡱⡲⠁⠀⠀⠀⠀⠀⠀⢀⢁⡇⡜⡸⡰⠁⢀⢃⢧⠋⠀⡴⠃⠀
⡢⣀⠀⠳⣍⢄⠀⠙⠢⣉⠚⠲⢿⡓⠒⠁⡘⣄⠀⠑⠜⢕⣌⢺⡦⢇⠱⢹⠒⠁⠙⢢⠈⡁⡎⠀⠀⠰⡇⡸⣀⣀⠸⣑⡺⡰⢠⠎⡠⠙⣰⠇⡎⢄⠽⢱⡔⠉⠁⠆⠀⠀⠀⢸⢸⢀⢠⢳⠁⠀⠈⣼⠇⢀⡞⠀⠀⠀
⠈⠓⣕⣄⠈⠣⣕⠢⡀⠀⠉⠀⠲⡛⡁⢣⠀⠈⠢⡀⠀⠑⢝⣍⡣⣢⡑⠡⠱⡀⠀⢨⠀⠄⡁⠰⠁⣿⠀⡇⡇⢸⠰⢾⠳⠃⣿⠉⠤⢼⢳⢜⠕⢹⣸⠎⠑⢤⡤⠆⠀⠀⠀⡆⡆⡎⢎⡇⠀⢠⢓⡏⠀⡞⠀⠀⠀⠀
⠀⠀⠈⠓⢕⠠⣈⠓⢍⡢⣄⠀⠀⠈⠪⡂⢝⢄⠀⠈⠳⣄⠀⢰⢝⣾⠳⣸⢡⢃⠀⠰⢰⢁⠏⣰⠀⣏⠒⠓⡇⢸⠌⠇⠘⡄⡷⢤⢞⠿⠛⣇⢂⠎⠁⠑⢢⠎⡇⠀⠀⠀⠀⡇⠟⡔⡜⠀⠠⢣⢺⠁⢸⠁⠀⠀⠀⠀
⠵⣂⢤⡀⠀⠉⠐⠩⠔⣓⢦⣑⢦⡀⠀⠈⠐⢩⣗⢄⡀⠀⠁⢸⠈⡮⡡⡎⢿⡘⣧⡞⢄⠐⠂⠐⠀⠋⢄⡠⠃⠜⠃⠭⠴⠑⠜⢧⡇⠀⠂⢰⠁⠀⠀⡔⡇⠀⡧⠤⣀⠀⡰⢋⣌⠜⠀⡔⡡⠁⡎⠀⡆⠀⠀⠀⠀⠀
⠀⠈⠑⢮⡢⡀⠀⠀⠀⠀⠑⠨⠢⡙⢦⡀⢠⠏⢸⡛⢽⠀⣀⡎⠀⠈⠓⠀⣽⠯⠥⠃⠀⢱⠤⠚⣉⣉⣉⣉⣉⣉⡙⠒⢄⠀⠀⢀⠊⠀⠁⠈⠓⠀⢺⢆⠇⢸⡇⠀⡼⢪⢴⠏⡇⡠⢊⠔⠀⡼⠀⣰⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠙⠔⣄⠀⠀⠀⠀⠀⠑⠨⡢⣙⢬⣟⠀⣧⠀⢀⡤⢿⠉⠉⠉⣉⣉⣉⣉⡉⠉⢹⠜⠒⠚⠙⠛⠛⠛⠛⠋⠛⠒⠻⣍⠋⠙⠉⠋⡛⠙⣋⢋⠉⠛⢦⡿⡀⣸⠞⣡⢾⡁⠯⠂⠁⠀⡜⠁⢰⠃⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠈⢎⢆⠀⠀⠀⠀⠀⠀⠉⢪⠏⠈⣗⣚⠲⡎⡤⠘⠛⠛⠟⠚⠛⠛⢛⠋⠉⠋⠍⣉⣉⣉⣉⣉⣉⣉⣉⣉⡩⠝⠉⡏⠉⠉⢉⣏⣉⣯⣭⡉⡗⠚⡗⠋⠣⣞⠕⢺⠠⠀⠀⡠⠊⠀⡠⠃⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠈⢪⠢⡀⠀⠀⠀⠀⠀⣸⣾⢼⡃⣤⠀⡇⡅⠀⠀⠀⠀⠐⠷⠂⠀⠈⠒⠀⣀⠀⠀⠀⢰⡆⠀⠀⠀⡀⠄⠊⠀⠀⠀⠈⠉⠉⠉⠉⠀⡇⠀⡇⠀⢰⠈⡧⣼⡀⠖⠋⠀⣠⠞⠁⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠑⠬⣢⠄⠀⣀⢼⢹⣿⠏⡆⠿⠀⡷⠧⠤⠤⢤⣄⢰⡇⢸⡆⣿⠀⡇⠀⠁⠢⣄⢸⡇⢀⠄⠈⠀⠰⣷⣄⠀⠀⢀⣴⠟⠀⠀⠀⡁⠀⡇⠀⢸⠀⡇⣿⠀⡄⠤⠊⠁⠀⠀⠀⠀⠀⠀⠀⢀⡠⠊
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠉⢹⡸⡀⠀⡇⠀⠀⣇⠀⠀⠀⠀⢸⢸⡇⣸⡇⣿⣀⡇⢀⡀⢈⣷⢸⡇⢸⠀⠀⠀⠀⠈⠻⣷⣴⡟⠁⠀⠀⠀⠀⡄⠀⣇⠀⢘⡆⡧⡿⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠊⢀⠔
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⡄⠀⡆⠀⠀⣿⠀⠀⠀⠀⢸⢸⡟⢻⡟⢿⠛⡇⠘⠋⢨⡷⢀⡀⢸⠀⠀⠀⠀⢀⣴⠟⠻⣷⣄⠀⠀⠀⠀⡅⠀⡏⢃⢨⡟⡵⡓⠳⡀⠀⠀⠀⠀⠀⠀⠀⠀⡴⠃⢠⠎⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠳⡇⠀⡦⠤⣀⣏⡟⢄⠀⠁⠀⢸⡇⢸⡇⢸⠀⣿⠀⠀⡠⠛⢸⣧⠸⡀⠀⠀⠸⠟⠁⠀⠀⠈⠻⠗⢀⣴⠟⢹⢹⡃⢼⠾⠒⣡⣧⠀⣷⣠⠤⣄⠀⢀⡠⠔⠋⠀⡠⠃⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣄⡇⠀⠀⣿⡇⠀⠳⣆⠀⠈⠃⠈⠁⠈⠀⠉⠀⠀⡇⢀⣘⣧⡀⠀⢄⠀⠀⠀⡆⠀⠀⠀⢀⡴⠟⠀⠀⢸⢸⡅⣮⡷⠬⢧⡞⠀⡏⡇⠀⢸⠁⠀⠀⣀⠤⠊⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡴⢳⠒⢲⣿⣇⠀⠀⠈⢦⣀⣸⢀⣀⣸⣀⣲⣤⡤⣿⠗⠒⠒⠚⣿⢤⣵⡀⠀⡇⠀⣠⡪⠋⠀⡖⠚⠒⣻⢸⠆⢻⢱⣬⡔⡇⠀⡗⠧⠤⠼⠒⠉⠉⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢦⢧⠢⢏⣻⡄⠨⣍⡙⠛⠒⡟⡲⠶⢖⠁⠈⣿⣡⠞⠁⢘⠀⠀⠂⠈⠢⣑⣍⠉⠉⢹⡆⠉⡉⠉⠉⢽⣹⠿⠞⠁⣎⣡⣀⡋⠁⣼⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡟⠈⠀⠀⠀⠉⡷⣶⢷⣖⠚⠚⠓⡒⠈⠉⠉⠁⠄⠰⣀⠀⡀⠀⠀⣀⡒⢄⠈⠉⠉⠉⡉⠛⠻⢿⡿⣏⡉⠀⠐⢟⣆⠀⠈⠉⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣷⠀⠀⢀⡠⣺⢶⠃⠀⢹⠀⠀⠠⠀⠄⠀⢀⠀⠀⠈⠉⠙⠂⠐⠋⠉⠁⠀⠀⠀⢠⠋⠈⢁⠒⢼⠁⠀⠉⠳⢢⢌⡪⣂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢑⣷⢶⣋⡠⢊⡌⠀⢀⠘⣇⠀⠀⡀⠀⠀⠀⡀⡠⠀⠆⠀⠁⠀⠄⢀⠀⠀⠀⢀⠀⢑⠢⢆⡀⣸⡀⠀⠀⠀⠀⠀⠙⢏⢦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡠⠔⠋⠈⠉⠒⠚⠁⢀⠐⠁⠀⢹⣀⠀⠐⡀⠀⠀⢈⣠⠤⢦⣀⣂⣐⣀⣀⣀⡁⠀⠀⠂⡌⠀⠀⣸⡁⠈⠂⢄⠀⠀⠀⠀⠈⡜⡊⢒⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠖⠉⠈⠀⠀⠀⠀⠀⠀⡰⠁⠀⠀⡠⢺⠓⣅⠀⠃⠀⣠⠔⣉⠶⢁⣀⣀⣀⣀⣀⠀⠈⠉⠁⠀⠰⠀⠀⡴⢻⠈⠒⢄⠀⠁⡀⠀⠀⠀⢇⠁⠘⢄⠑⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠜⠁⠀⠀⠀⠀⠀⠀⠀⠀⡘⠀⠀⢀⠜⠀⣼⠀⠈⢣⡠⠊⡠⠘⠁⠀⠀⠀⠉⠈⠀⠀⠀⠀⠀⠀⠀⣰⠜⠀⢸⡄⠀⠀⠑⡀⠘⠄⠀⠸⡜⠀⠀⠀⠉⠁⠙⢆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣀⠎⠊⠀⠀⠀⠀⠀⠀⠀⠀⢠⠁⡠⠂⡎⠀⣽⠹⠀⠀⣾⡦⢎⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⠜⠁⢠⢋⣿⢹⡄⠀⠀⠐⠀⡈⢖⡝⠀⠀⠀⠀⠀⠀⠀⠑⢱⡀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢀⡠⠔⢺⠋⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⡐⠀⠐⠀⢬⠹⡀⠣⡀⠀⠄⠈⠳⣄⠐⠨⠄⠃⠂⠀⠀⠁⠘⢚⠔⠁⠀⠁⡆⣳⢭⢟⣟⣒⠒⡒⠭⠒⠁⠘⢄⠀⠀⠀⠀⠀⠀⠀⠐⡹⡓⢤⣀⠀⠀⠀⠀⠀
⢀⠤⠤⠚⠁⠔⣨⠇⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡰⠁⠀⠀⡘⡾⠀⢳⢄⠈⠢⣔⡀⠀⠀⠙⠲⠦⢦⡥⣤⠤⠵⠊⠁⠀⠀⣀⡤⠚⡠⠊⠎⢸⢇⠀⠀⠀⠀⠀⠀⠀⠡⡀⠀⠀⠀⠀⠀⠀⠀⠹⡂⠭⡙⠲⢤⣀⠀
⠕⠀⠉⠀⠀⡰⠣⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⠁⠀⠀⠀⣼⠁⡇⠀⢢⡑⠄⠀⠈⡏⠒⠢⠤⣄⣀⣀⣀⡠⠤⠤⠖⠚⠉⢀⠔⠊⢀⠞⠂⡎⢸⡀⠀⠀⠀⠀⠀⠀⠀⠈⠄⠀⠀⠀⠀⠀⠀⠐⠝⡄⠱⡀⠊⠆⠙
⠀⠀⠀⠀⣰⠓⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡠⠁⠀⠀⠀⢐⡇⠐⢳⠀⢀⠈⠢⣀⠀⡁⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⠤⠔⠊⠀⠀⠐⣡⠊⡼⠁⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠺⡄⠀⠀⠈⠀
⠀⠀⠀⢰⠣⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⢁⡄⡀⠀⠀⣾⠀⠀⢊⢧⠀⠱⡀⠀⠉⢃⠒⠒⠤⠤⣀⣀⠁⠀⠀⠀⠀⠀⠀⠀⢀⠔⠁⡰⡑⠀⠀⢻⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡘⡄⠀⠀⢂
⠀⠀⢠⠣⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⡠⣀⠴⠋⠈⢮⣀⠀⢘⠀⠀⠀⠠⠳⡀⠈⠐⢄⡎⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠔⠁⢀⠜⡁⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⡱⠀⠀⠈
⠀⠀⠘⣄⣂⠤⠤⠤⠤⢀⣀⣠⠤⠗⠊⠁⠀⠀⠀⠀⣹⠝⡦⠀⠀⠀⠀⠀⠙⢆⠀⠀⠉⠁⠢⠤⣀⣀⣀⡀⠀⢀⡠⠐⠈⠁⣠⢔⠁⠈⠀⠀⠀⠀⢸⡀⠀⢀⠠⣠⠴⠓⠒⠒⠛⠛⠓⠲⠦⠤⣤⣀⣐⣠⣌⡇⠀⠀
⠀⠀⠀⠀⠈⠉⠉⠉⠉⠉⠁⠀⠀⠀⠀⠀⢀⡠⠔⠞⠁⠈⠰⠀⠀⠀⠀⠀⠀⠀⠠⡑⢆⠀⠀⠀⠀⠀⠀⠀⠀⠈⠁⠀⢠⠖⠍⠀⠁⠀⠀⠀⠀⠀⠀⢸⠋⢄⢷⡉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⠔⠪⠁⠊⠀⠀⠀⠀⠐⠀⠀⠀⠀⠀⠀⠀⠈⢠⠑⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠁⠀⠀⠈⠓⢤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
"""

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def loading_fake(text):
    print(f"\n{C_ORANGE}[*] {text}{C_RESET}")
    for _ in range(3):
        for char in "|/-\\":
            sys.stdout.write(f"\r{C_LIGHTBLUE}[{char}] Menghubungkan ke server...{C_RESET}")
            sys.stdout.flush()
            time.sleep(0.1)
    print(f"\n{C_RED}[!] Akses Ditolak. Firewall mendeteksi aktivitas mencurigakan!{C_RESET}")
    time.sleep(1.5)

def main_menu():
    clear_screen()

    print(lolcat("=" * 53))
    print(f"{C_RED}             [!] HIDDEN CONTENT / SPOILER [!]{C_RESET}")
    print(lolcat("=" * 53))
    print()

    print(f"{C_LIGHTBLUE}? ADSPHISHING - ULTIMATE PHISHING TOOLKIT ?{C_RESET}\n")

    # ASCII ART TETAP ADA, diberi warna lolcat
    print(lolcat(ASCII_ART))

    print(lolcat("  ADV-PHIS  ") + f"{C_LIGHTBLUE}OTP BYPASS PHISHING TOOL{C_RESET} {C_RED}[v 2.0]{C_RESET}")
    print(f"{C_ORANGE}{'='*20}{C_LIGHTBLUE}{'='*15}{C_RED}{'='*18}{C_RESET}")
    print(f"{C_LIGHTBLUE}[ Follow on github : https://github.com/MrzonCipherGhost77 ]{C_RESET}\n")

    print(f"{C_ORANGE}[{C_LIGHTBLUE}===================={C_RED}>>{C_ORANGE}]{C_RESET}")
    print(f"        {C_LIGHTBLUE}Author : MrzoneCipherGhost77{C_RESET}")
    print(f"{C_ORANGE}[{C_LIGHTBLUE}===================={C_RED}>>{C_ORANGE}]{C_RESET}\n")

    print(f"{C_RED}Oke Jont Select Any Option :{C_RESET}\n")

    menus = [
        "[01] Tiktok", "[02] Facebook-TFQ", "[03] Instagram-TFQ", "[04] Twitter-TFQ",
        "[05] OLA-TFQ", "[06] Google-TFQ", "[07] Apple-TFQ", "[08] Microsoft-TFQ",
        "[09] 3D-Secure", "[10] IndoHome-Followers", "[11] IndoHome-TFQ", "[12] WhatsApp-TFQ",
        "[13] Telegram-TFQ", "[14] PayPal-TFQ", "[15] Netflix-TFQ", "[16] Steam-TFQ",
        "[17] Twitter-TFQ", "[18] Flipkart-TFQ", "[19] WordPress", "[20] SnapChat-TFQ",
        "[21] ProtonMail-TFQ", "[22] StackOverflow", "[23] Twitch-TFQ", "[24] Ajio-TFQ",
        "[25] CryptoCurrency", "[26] Bank-TFQ", "[27] Pinterest", "[99] Exit"
    ]

    for i in range(0, len(menus), 4):
        row = menus[i:i+4]
        colored_row = []
        for j, item in enumerate(row):
            if j % 3 == 0:
                colored_row.append(f"{C_ORANGE}{item:<25}{C_RESET}")
            elif j % 3 == 1:
                colored_row.append(f"{C_LIGHTBLUE}{item:<25}{C_RESET}")
            else:
                colored_row.append(f"{C_RED}{item:<25}{C_RESET}")
        print("  ".join(colored_row))

    print(f"\n{C_RED}[ + ]==================================================[ + ]{C_RESET}")

def run_tool():
    while True:
        main_menu()
        pilihan = input(f"{C_ORANGE}  [ ? ] What You Want to Choose : {C_RESET}")

        if pilihan == '99':
            print(f"\n{C_RED}[!] Keluar dari sistem... Sampai jumpa, Ghost!{C_RESET}")
            time.sleep(1)
            sys.exit()
        elif pilihan in [str(i).zfill(2) for i in range(1, 28)]:
            clear_screen()
            print(f"\n{C_RED}=== MEMULAI MODUL EKSPLOITASI ==={C_RESET}")

            if pilihan == '01':
                loading_fake("Membuka celah keamanan TikTok")
                print(f"{C_GREEN}[+] Server TikTok berhasil di-bypass!{C_RESET}")
                time.sleep(0.5)
                print(f"{C_LIGHTBLUE}[*] Live Cyber: Memantau CCTV publik... (Fake){C_RESET}")
            elif pilihan == '02':
                loading_fake("Mencuri session token Facebook")
                print(f"{C_GREEN}[+] Token ditemukan: FAKE_TOKEN_12345XYZ{C_RESET}")
                time.sleep(0.5)
            elif pilihan == '26':
                loading_fake("Menyusup ke sistem Bank")
                print(f"{C_RED}[!] ACCESS DENIED! Sistem Bank terlalu aman.{C_RESET}")
            else:
                loading_fake("Menjalankan script Python")
                print(f"{C_LIGHTBLUE}[*] Live CCTV: Menghubungkan ke kamera jalan raya...{C_RESET}")
                print(f"{C_GREEN}[+] Gambar berhasil dimuat (Simulasi){C_RESET}")

            input(f"\n{C_ORANGE}Tekan Enter untuk kembali ke menu...{C_RESET}")
        else:
            print(f"\n{C_RED}[!] Pilihan tidak valid! Pilih angka yang ada di menu.{C_RESET}")
            time.sleep(1)

if __name__ == "__main__":
    try:
        run_tool()
    except KeyboardInterrupt:
        print(f"\n\n{C_RED}[!] Program dihentikan paksa oleh user.{C_RESET}")
        sys.exit()