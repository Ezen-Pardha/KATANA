
# -*- coding: utf-8 -*-

import names
from squish import *


def main():

   
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 74, 18, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 82, 23, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel), 81, 28, Qt.NoModifier, Qt.LeftButton)

    
    test.verify(
        waitForObjectExists(names.systemTestScreen_emergency_QLabel, 79965),
        "System Test screen is displayed - Emergency Stop indicator is visible"
    )

    test.verify(
        waitForObjectExists(names.systemTestScreen_window_QLabel),
        "System Test screen is displayed - Window Detection indicator is visible"
    )

  
    test.compare(
        str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_9).text),
        "Home",
        "Home button is displayed on System Test screen"
    )

    test.compare(
        str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_2).text),
        "Back",
        "Back button is displayed on System Test screen"
    )

    

    test.log("Wired footswitch connection and pedal pressing verification requires a test fixture.")

    test.log("Fiber detection and fiber verification popup validation requires a test fixture.")

    test.log("Remote interlock status and error handling verification requires a test fixture.")

    test.log("Emergency stop (EMO) activation and error handling verification requires a test fixture.")

    test.log("Window detection verification requires a test fixture.")

    test.log("Wireless footswitch pairing status verification requires a test fixture.")

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_12), 83, 31, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 65, 30, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_8), 68, 95, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_13), 73, 45, Qt.NoModifier, Qt.LeftButton)
