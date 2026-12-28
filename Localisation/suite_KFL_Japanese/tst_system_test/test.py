# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_localization(language):
    objects = [
    waitForObjectExists(names.wdTitleBar_text_QLabel_22),
    waitForObjectExists(names.systemTestScreen_lbItem_QLabel),
    waitForObjectExists(names.systemTestScreen_lbState_QLabel),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_2),
    waitForObjectExists(names.frLeftButtons_lbText_QLabel_33),
    waitForObjectExists(names.systemTestScreen_pedalWired_QLabel),
    waitForObjectExists(names.systemTestScreen_pedalWireless_QLabel),
    waitForObjectExists(names.systemTestScreen_fiber_QLabel),
    waitForObjectExists(names.systemTestScreen_interlock_QLabel),
    waitForObjectExists(names.systemTestScreen_window_QLabel),
    waitForObjectExists(names.systemTestScreen_emergency_QLabel),
    waitForObjectExists(names.systemTestScreen_rPedal_QLabel),
    waitForObjectExists(names.systemTestScreen_lPedal_QLabel),
    waitForObjectExists(names.systemTestScreen_button_QLabel),
    waitForObjectExists(names.systemTestScreen_buttonState_QLabel),
    waitForObjectExists(names.systemTestScreen_lPedalState_QLabel),
    waitForObjectExists(names.systemTestScreen_rPedalState_QLabel),
    waitForObjectExists(names.systemTestScreen_emergencyState_QLabel),
    waitForObjectExists(names.systemTestScreen_windowState_QLabel),
    waitForObjectExists(names.systemTestScreen_interlockState_QLabel),
    waitForObjectExists(names.systemTestScreen_fiberState_QLabel),
    waitForObjectExists(names.systemTestScreen_pedalWirelessState_QLabel),
    waitForObjectExists(names.systemTestScreen_pedalWiredState_QLabel)
    ]
    
    expected_strings = [
    "Settings > System Test",
    "Item",
    "State",
    "Back",
    "Home",
    "Pedal (wired)",
    "Pedal (wireless)",
    "Fiber",
    "Remote Interlock",
    "Window",
    "Emergency Off",
    "Right Pedal",
    "Left Pedal",
    "Middle Button",
    "Released",
    "Released",
    "Released",
    "Released",
    "Detected",
    "Connected",
    "Connected",
    "Connected",
    "Not connected",
    "Connected"
]
    validate_localization(
        objects,
        "System Test",
        expected_strings,
        language,
        EXCEL_PATH
    )
    

def main():
    test.log("Home>>Settings>>System test ")
    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12), 115, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel))
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_22).text), "Ajustes > Prueba del sistema")    
    verify_login_localization("Japanese") 
    test.fail("Strings item, state, pedal(wired), connected, pedal (wireless), not connected, window, detected, emergency off, released, middle button are not found in excel")
    
    
    
