# -*- coding: utf-8 -*-

import names
from common import *
def main():
    test.log("This TC contains the Tags from GEN-FEA-006-GEN-FEA-007")
    select_wired_footswitch()

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_19))
    snooze(5)
    clickButton(waitForObject(names.numpad_pbBottomLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomMiddle_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomRight_NumpadButton))
    clickButton(waitForObject(names.numpad_pbMiddleMiddle_NumpadButton))
    test.compare(str(waitForObjectExists(names.frCenterButtons_lbMessage_QLabel).text), "Incorrect passcode entered")

    clickButton(waitForObject(names.numpad_pbFooterLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbFooterLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbFooterLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbFooterLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomLeft_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomMiddle_NumpadButton))
    clickButton(waitForObject(names.numpad_pbBottomRight_NumpadButton))
    clickButton(waitForObject(names.numpad_pbMiddleLeft_NumpadButton))

    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text), "Home")


    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_5))
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel).text), "Log off")
    test.compare(
    str(waitForObjectExists(names.wdCentral_div_style_line_height_130_Are_you_sure_you_want_to_log_off_the_system_div_QLabel_2).text)
    .replace('<div style="line-height:130%">', '')
    .replace('</div>', '')
    .strip(),
    "Are you sure you want to log off the system?"
)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_19))
    test.compare(str(waitForObjectExists(names.header_text_QLabel).text), "LOGIN")


