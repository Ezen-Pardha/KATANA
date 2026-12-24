# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [

        waitForObjectExists(names.wdTitleBar_text_QLabel_24),
        waitForObjectExists(names.systemTestScreen_lbItem_QLabel),
        waitForObjectExists(names.systemTestScreen_lbState_QLabel),
        waitForObjectExists(names.systemTestScreen_pedalWired_QLabel),
        waitForObjectExists(names.systemTestScreen_pedalWiredState_QLabel),
        waitForObjectExists(names.systemTestScreen_pedalWireless_QLabel),
        waitForObjectExists(names.systemTestScreen_pedalWirelessState_QLabel),
        waitForObjectExists(names.systemTestScreen_fiber_QLabel),
        waitForObjectExists(names.systemTestScreen_fiberState_QLabel),
        waitForObjectExists(names.systemTestScreen_interlock_QLabel),
        waitForObjectExists(names.systemTestScreen_interlockState_QLabel),
        waitForObjectExists(names.systemTestScreen_window_QLabel),
        waitForObjectExists(names.systemTestScreen_windowState_QLabel),
        waitForObjectExists(names.systemTestScreen_emergency_QLabel),
        waitForObjectExists(names.systemTestScreen_emergencyState_QLabel),
        waitForObjectExists(names.systemTestScreen_rPedal_QLabel),
        waitForObjectExists(names.systemTestScreen_rPedalState_QLabel),
        waitForObjectExists(names.systemTestScreen_lPedal_QLabel),
        waitForObjectExists(names.systemTestScreen_lPedalState_QLabel),
        waitForObjectExists(names.systemTestScreen_button_QLabel),
        waitForObjectExists(names.systemTestScreen_buttonState_QLabel),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_2),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_33)
    ]

    expected_strings = [
        "Settings > System Test",
        "Item",
        "State",
        "Pedal (wired)",
        "Connected",
        "Pedal (wireless)",
        "Not connected",
        "Fiber",
        "Connected",
        "Remote Interlock",
        "Connected",
        "Window",
        "Detected",
        "Emergency Off",
        "Released",
        "Right Pedal",
        "Released",
        "Left Pedal",
        "Released",
        "Middle Button",
        "Released",
        "Back",
        "Home"
    ]

    validate_localization(
        objects,
        "System Test",
        expected_strings,
        language,
        EXCEL_PATH
    )

def main():

    test.log("Home >> Settings >> System Test")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 244, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_5), 117, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 65, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 86, 31, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel), 126, 32, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Greece")
    test.fail("Strings item, state, pedal(wired), connected, pedal (wireless), not connected, window, detected, emergency off, released, middle button are not found in excel")
