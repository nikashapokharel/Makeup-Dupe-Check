from colormath2.color_diff import delta_e_cie2000
from dupe_check.convert import hex_to_rgb, rgb_to_lab

def shade_distance(hex1, hex2):
    #Score how different two shades look. 0 means identical.
    # 1. turn hex1 into Lab 
    rgb1 = hex_to_rgb(hex1)
    lab1 = rgb_to_lab(rgb1)
    # 2. do the same for hex2
    rgb2 = hex_to_rgb(hex2)
    lab2 = rgb_to_lab(rgb2)
    # 3. return delta_e_cie2000 of the two Lab colors
    return delta_e_cie2000(lab1, lab2)
