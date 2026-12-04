# -*- coding: utf-8 -*-

import names
from common import *
def verify_login_passcode():

    mouseClick(
        waitForObject(names.frLeftButtons_lbIcon_WdIcon_7))
    mouseClick(
        waitForObject(names.wdPopup_lbIcon_WdIcon_3))

    snooze(5)
    clickButton(waitForObject(names.numpad_pbBottomLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomMiddle_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomRight_NumpadButton))
    snooze(5)

    passcode = str(
        waitForObjectExists(names.inputFrame_passcodeInput_QLineEdit).text
    )

    if passcode == "***":
        test.passes("Passcode verification successful. Expected: 123")
    else:
        test.fail("Passcode verification failed. Expected: ***, Actual: " + passcode)

    clickButton(waitForObject(names.numpad_pbMiddleLeft_NumpadButton))

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_3))
    snooze(5)
    clickButton(waitForObject(names.numpad_pbBottomLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomMiddle_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomRight_NumpadButton))
    clickButton(waitForObject(names.numpad_pbMiddleMiddle_NumpadButton))

    test.compare(
        str(waitForObjectExists(names.frCenterButtons_lbMessage_QLabel).text),
        "Incorrect passcode entered"
    )

    for _ in range(4):
        clickButton(waitForObject(names.numpad_pbFooterLeft_NumpadButton))
    snooze(5)
    clickButton(waitForObject(names.numpad_pbBottomLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomMiddle_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomRight_NumpadButton))
    clickButton(waitForObject(names.numpad_pbMiddleLeft_NumpadButton))


def main():
    test.log("This TC contains SVV tags from GUI-LOG-001-GUI-LOG-005")
    select_wired_footswitch()
    log_off()
    verify_login_passcode()

