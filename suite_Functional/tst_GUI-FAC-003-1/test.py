
# -*- coding: utf-8 -*-

import names

def main():

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 103, 23, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))

    mouseClick(waitForObject(names.homeScreen_HomeScreen), 378, 393, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbPhysician_QLabel), 327, 23, Qt.NoModifier, Qt.LeftButton)

    snooze(2)

    # Capture Lithotripsy image
    image_object = waitForObject(names.homeScreen_btLithotripsy_WdToolButton)

    image_pixmap = grabWidget(image_object)
    image = image_pixmap.toImage()

    image_width = image.width
    image_height = image.height

    image_colors = {}

    for x in range(image_width):
        for y in range(image_height):

            pixel = image.pixel(x, y)

            alpha = (pixel >> 24) & 255
            red = (pixel >> 16) & 255
            green = (pixel >> 8) & 255
            blue = pixel & 255

            if alpha > 200:

                # Ignore neutral background colors
                if max(red, green, blue) - min(red, green, blue) > 40:

                    rgb = (red, green, blue)
                    image_colors[rgb] = image_colors.get(rgb, 0) + 1

    if not image_colors:
        test.fail("No colored pixels found in image")
        return

    image_color = max(image_colors, key=image_colors.get)

    test.log("IMAGE FOREGROUND RGB: " + str(image_color))
    test.log("IMAGE COLOR PIXEL COUNT: " + str(image_colors[image_color]))

    # Navigate to text screen
    clickButton(image_object)

    snooze(2)

    # Capture text
    text_object = waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel)

    text_pixmap = grabWidget(text_object)
    text_image = text_pixmap.toImage()

    text_width = text_image.width
    text_height = text_image.height

    text_colors = {}

    for x in range(text_width):
        for y in range(text_height):

            pixel = text_image.pixel(x, y)

            alpha = (pixel >> 24) & 255
            red = (pixel >> 16) & 255
            green = (pixel >> 8) & 255
            blue = pixel & 255

            if alpha > 200:

                # Ignore neutral background colors
                if max(red, green, blue) - min(red, green, blue) > 40:

                    rgb = (red, green, blue)
                    text_colors[rgb] = text_colors.get(rgb, 0) + 1

    if not text_colors:
        test.fail("No colored pixels found in text")
        return

    text_color = max(text_colors, key=text_colors.get)

    test.log("TEXT FOREGROUND RGB: " + str(text_color))
    test.log("TEXT COLOR PIXEL COUNT: " + str(text_colors[text_color]))

    # Compare image and text colors
    test.log("Comparing image and text colors...")

    if image_color == text_color:
        test.passes(
            "PASS: Observed text color of the Lithotripsy button "
            "matches the factory preset color. "
            "Image RGB: " + str(image_color) +
            " | Text RGB: " + str(text_color)
        )
    else:
        test.fail(
            "FAIL: Observed text color of the Lithotripsy button "
            "does not match the factory preset color. "
            "Image RGB: " + str(image_color) +
            " | Text RGB: " + str(text_color)
        )
        
    
   
