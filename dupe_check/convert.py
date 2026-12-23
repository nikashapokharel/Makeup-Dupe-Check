from colormath2.color_objects import sRGBColor, LabColor
from colormath2.color_conversions import convert_color

def hex_to_rgb(hex_code):
    #remove hashtag
    text = hex_code.removeprefix("#")
    # length check to handle values shorter or longer than 6
    if len(text)!= 6:
        raise ValueError("Color must have 6 hex digits.")
    #divide and assign three colors
    red = int(text[0:2], 16)
    green = int(text[2:4], 16) 
    blue = int(text[4:6], 16)
    #return all three
    return red, green, blue

def rgb_to_lab(rgb):
    #Turn (red, green, blue) into a Lab color
    red, green, blue = rgb
    color = sRGBColor(red, green, blue, is_upscaled=True)
    #convert `color` to LabColor and return it
    result = convert_color(color, LabColor)
    return result
