
# -*- coding: utf-8 -*-

import names


def get_dominant_color(widget):
    # Capture the widget image
    image_pixmap = grabWidget(widget)
    image = image_pixmap.toImage()

    image_width = image.width
    image_height = image.height

    image_colors = {}

    # Identify colored pixels
    for x in range(image_width):
        for y in range(image_height):
            pixel = image.pixel(x, y)

            alpha = (pixel >> 24) & 255
            red = (pixel >> 16) & 255
            green = (pixel >> 8) & 255
            blue = pixel & 255

            if alpha > 200:
                if max(red, green, blue) - min(red, green, blue) > 40:
                    rgb = (red, green, blue)
                    image_colors[rgb] = image_colors.get(rgb, 0) + 1

    if not image_colors:
        return None

    # Return the most frequently occurring colored pixel
    dominant_color = max(image_colors, key=image_colors.get)

    return dominant_color


def main():

    # Step 1: Select Wired footswitch
    mouseClick(
        waitForObject(names.wdPopup_lbIcon_WdIcon),
        75, 14,
        Qt.NoModifier,
        Qt.LeftButton
    )

    clickButton(
        waitForObject(names.footswitchPopup_pbWired_WdPushButton)
    )

    # Step 2: Verify BPH button on Home Screen
    bph_button = waitForObject(
        names.homeScreen_btBph_WdToolButton
    )

    test.compare(
        str(bph_button.objectName),
        "btBph"
    )

    # Step 3: Capture BPH button colour
    image_color = get_dominant_color(bph_button)

    if image_color is None:
        test.fail("No colored pixels found in BPH button image")
        return

    # Step 4: Navigate to Factory Preset Selection screen
    mouseClick(
        waitForObject(names.homeScreen_lbIcon_WdIcon_3),
        128, 64,
        Qt.NoModifier,
        Qt.LeftButton
    )

    # Step 5: Verify Enucleation text
    text_object = waitForObject(
        names.wdScrollArea_lbText_WdOutlinedLabel
    )

    test.compare(
        str(text_object.text),
        "Enucleation"
    )

    # Step 6: Capture Enucleation text colour
    text_color = get_dominant_color(text_object)

    if text_color is None:
        test.fail("No colored pixels found in Enucleation text")
        return

    # Step 7: Compare BPH image and Enucleation text colours
    if image_color == text_color:

        test.passes(
            "Observed text color of the BPH button matches the factory preset color. "
            "Image RGB: %s | Text RGB: %s"
            % (image_color, text_color)
        )

    else:

        test.fail(
            "BPH button color does not match the Enucleation factory preset text color. "
            "Image RGB: %s | Text RGB: %s"
            % (image_color, text_color)
        )
