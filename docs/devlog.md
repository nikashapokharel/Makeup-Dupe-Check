## Learning Journal

## **Dec 21**: Converting a hex color to rgb

- **Goal**: Build a translator/convertor that translates a hex code color (like #C4627A) to three numbers.

- **What I did**:
    - Created a hex_to_rgb function which takes a hex color code as a string input.
    - Used removeprefix() function to remove the hashtag.
    - Created three variables red, green, blue to assign different parts of the color
    - Returned the three new variables.

- **What I learned**:
    - removeprefix() is a helpful built-in method that allows me to remove a specified substring from the very beginning of a string.
    - A six-digit hex color is just two digits each for red, green and blue.
    - raise is used to manually trigger an exception to immediately stop normal program execution 

- **Next Step**:
    - Get all 3 colors working and testing them.


## **Dec 21**: Adding Tests for a method

- **Goal**: Add 2 tests to check whether our hex_to_rgb() function works.

- **What I did**:
    - Created a tests folder which has a test file for this function.
    - Added two tests where one checks normal functionality (it behaves how it should) and another checks when color code is < 6.

- **What I learned**:
    - import pytest loads the pytest library into the test file so I can use its tools.
    - assert goes in the tests to check that a result is what you expected.
    - pytest.raises goes in the tests when the expected result is an error.
    - Both tests passed and I checked this by using pyton -m pytest.

- **Next Step**:
    - Convert RGB to Lab, which is closer to how human eyes see color.

## **Dec 22**: Converting RGB to LAB 

- **Goal**: Add a function that takes a color as red, green and blue numbers and gives back the same color as L, a and b.

- **Why do this**:
    - In RGB, two pairs of colors can be the same "number distance" apart, yet one pair looks nearly identical and the other clearly different. Our eyes are more sensitive to some changes than others, and RGB ignores that. Lab was designed around human vision, so a small difference in numbers much more often means a small difference to your eye.

- **What I did**:
    - Created an rgb_to_lab() function that takes (red, green, blue).
    - Used sRGBColor and convert_color() from the colormath2 library to convert it to LabColor.

- **What I learned**:
    - Lab uses L for lightness, a for green to red, and b for blue to yellow.
    - is_upscaled=True tells the library my values go from 0 to 255.
    
## **Dec 22**: Check how similar two shades are

- **Goal**: Add a function that calculates shade distance i.e. how much two shades differ.

- **Why do this**:
    - This is the heart of the app. It will help us check similarity/difference between shades.

- **What I did**:
    - Used the colormath2 library to import the delta_e_cie2000 function. 
    - Added a function that takes two hex colors as input.
    - Used our previous functions to convert hex to rgb then rgb to lab.
    - Calculated the shade distance using the delta_e_cie2000 function and return it.

- **What I learned**:
    - In the delta_e_cie2000 function, Delta E (ΔE) means "how different two colors are", and CIE 2000 (CIEDE2000) is the formula. It takes two Lab colors and it returns one number. 
    - 0 is identical, around 1 to 2 is hard to tell apart, and 10 or more is clearly different. 


