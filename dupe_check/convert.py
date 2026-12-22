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