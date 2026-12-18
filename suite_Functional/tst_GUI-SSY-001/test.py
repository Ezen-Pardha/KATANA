
# -*- coding: utf-8 -*-

import names


def main():
    test.log("GUI-SSY-001-GUI-SSY-003")
    test.log("SVV TAG: GUI-SSY-001 System Settings Brightness Adjustment")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 31, 5, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))

    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4), 400, 36, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon), 51, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2), 25, 12, Qt.NoModifier, Qt.LeftButton)

    """ Enter Physician1"""
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_P_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_h_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_y_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_c_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_n_KeyButton))

    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_1_KeyButton))

    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 112, 30, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_5), 123, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_11), 18, 28, Qt.NoModifier, Qt.LeftButton)

    sendEvent("QMoveEvent", waitForObject(names.o_ScreenSwitcher), 11, -66, 1298, 220)

    """Verify My Preferences screen"""
    preference_text = str(
        waitForObjectExists(names.frRightButtons_lbText_QLabel_9).text
    )

    if preference_text == "My Preferences":
        test.passes("Successfully navigated to the My Preferences screen.")
    else:
        test.fail("Failed to navigate to My Preferences screen. Actual text: %s" % preference_text)

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8), 183, 24, Qt.NoModifier, Qt.LeftButton)

    """Increase brightness by 10 clicks (assuming 5% per click)"""
    for i in range(10):
        mouseClick(
            waitForObject(names.userSettingsWidget_text_QLabel),
            707, 24,
            Qt.NoModifier,
            Qt.LeftButton
        )
        snooze(0.2)

    brightness_max = str(
        waitForObjectExists(names.frBody_lbValue_QLabel).text
    ).replace("%", "").strip()

    if brightness_max == "100":
        test.passes("Successfully adjusted screen brightness to 100%.")
    else:
        test.fail(
            "Failed to adjust screen brightness to 100%%. Expected: 100 | Actual: %s"
            % brightness_max
        )
    """Decrease brightness by 18 clicks (assuming 5% per click)"""
    for i in range(18):
        mouseClick(
            waitForObject(names.userSettingsWidget_text_QLabel),
            534, 24,
            Qt.NoModifier,
            Qt.LeftButton
        )
        snooze(0.2) 

    brightness_min = str(
        waitForObjectExists(names.frBody_lbValue_QLabel).text
    ).replace("%", "").strip()

    if brightness_min == "10":
        test.passes("Successfully adjusted screen brightness to 10%.")
    else:
        test.fail(
            "Failed to adjust screen brightness to 10%%. Expected: 10 | Actual: %s"
            % brightness_min
        )
  
    
    """Increase screen brightness to 100%"""
    
    increase_positions = [
        (13, 13), (41, 9), (70, 15), (90, 12), (116, 12),
        (121, 15), (117, 7), (139, 12), (149, 12), (170, 9),
        (201, 14), (224, 14), (230, 17), (246, 10), (284, 8),
        (314, 8), (333, 7), (354, 7), (360, 7), (369, 7),
        (392, 7)
    ]
    
    for x, y in increase_positions:
        mouseClick(waitForObject(names.frBody_bar_WdProgressBar),
                   x, y, Qt.NoModifier, Qt.LeftButton)
    
    """Verify brightness is 100%"""
    test.compare(
        str(waitForObjectExists(names.frBody_lbValue_QLabel).text),
        "100"
    )
    test.passes("Screen brightness successfully increased to 100% using picker wheel")
    
    """Decrease screen brightness to 10%"""
    
    decrease_positions = [
        (382, 19), (359, 20), (338, 18), (309, 19), (305, 14),
        (274, 19), (253, 16), (229, 16), (193, 14), (175, 13),
        (148, 12), (144, 13), (114, 15), (92, 16), (67, 17),
        (30, 19), (11, 18)
    ]
    
    for x, y in decrease_positions:
        mouseClick(waitForObject(names.frBody_bar_WdProgressBar),
                   x, y, Qt.NoModifier, Qt.LeftButton)
    
    """Verify brightness is 10%"""
    test.compare(
        str(waitForObjectExists(names.frBody_lbValue_QLabel).text),
        "10"
    )
    test.passes("Screen brightness successfully decreased to 10% using picker wheel")
    test.log("SVV TAG: GUI-SSY-002 System Settings Volume Adjustment")
    
    """Navigate to User Settings"""
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_12), 69, 0, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 70, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_6), 70, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 437, 98, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_11), 45, 30, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_8), 78, 32, Qt.NoModifier, Qt.LeftButton)
    
    """Select Volume settings"""
    mouseClick(waitForObject(names.userSettingsWidget_WdLabel, 151609), 662, 40, Qt.NoModifier, Qt.LeftButton)
    
    for i in range(4):
        mouseClick(waitForObject(names.userSettingsWidget_WdLabel), 663, 40, Qt.NoModifier, Qt.LeftButton)
    
    """Verify Volume settings"""
    test.compare(
        str(waitForObjectExists(names.userSettingsWidget_WdLabel).text),
        "Volume"
    )
    
    """Verify initial volume is 100%"""
    test.compare(
        str(waitForObjectExists(names.frBody_lbValue_QLabel_2).text),
        "100"
    )
    test.passes("Volume successfully increased to 100%")
    
    """Decrease volume from 100% to 25%"""
    for i in range(15):
        clickButton(waitForObject(names.userSettingsWidget_btDecrease_WdPushButton_2))
    
    """Verify volume is 25%"""
    test.compare(
        str(waitForObjectExists(names.frBody_lbValue_QLabel_2).text),
        "25"
    )
    test.passes("Volume successfully decreased to 25%")
    
    """Increase volume to 100%"""
    
    increase_positions = [
        (5, 20), (14, 12), (41, 12), (62, 12), (64, 21),
        (67, 12), (91, 13), (91, 13), (90, 11), (118, 9),
        (142, 9), (168, 9), (177, 9), (200, 11), (226, 11),
        (258, 11), (289, 17), (312, 16), (332, 17), (366, 15),
        (388, 12)
    ]
    
    for x, y in increase_positions:
        mouseClick(waitForObject(names.frBody_bar_WdProgressBar_2),
                   x, y, Qt.NoModifier, Qt.LeftButton)
    
    """Verify volume is 100%"""
    test.compare(
        str(waitForObjectExists(names.frBody_lbValue_QLabel_2).text),
        "100"
    )
    test.passes("Volume successfully increased to 100%")
    
    """Decrease volume to 25%"""
    
    decrease_positions = [
        (388, 17), (389, 14), (388, 13), (388, 24), (363, 17),
        (362, 12), (332, 17), (307, 17), (281, 17), (255, 17),
        (227, 15), (203, 11), (173, 14), (147, 17), (146, 16),
        (120, 16), (94, 15), (64, 15), (32, 18), (2, 18)
    ]
    
    for x, y in decrease_positions:
        mouseClick(waitForObject(names.frBody_bar_WdProgressBar_2),
                   x, y, Qt.NoModifier, Qt.LeftButton)
    
    """Verify volume is 25%"""
    test.compare(
        str(waitForObjectExists(names.frBody_lbValue_QLabel_2).text),
        "25"
    )
    test.passes("Volume successfully decreased to 25%")
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_12), 152, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 151, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_6), 151, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 30, 32, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_4), 222, 99, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 52, 89, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_10), 117, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_8), 81, 0, Qt.NoModifier, Qt.LeftButton)
    
        
