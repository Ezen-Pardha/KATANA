# -*- coding: utf-8 -*-
import names
from common import *

def main():
    test.log("This TC Contains SVV tags GUI-WPP-001 to GUI-WPP-004")
    select_wired_footswitch()
    settings_to_wireless_footswitch()

    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_15).text), "Settings > Wireless Footswitch")
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_18))
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text), "Settings")
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text), "Home")
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_3))
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    test.compare(str(waitForObjectExists(names.wirelessPedalPairingScreen_lbStepInstructionText_QLabel).text), "<p style=\"line-height:120%;font-size:25pt;\">With button on back of wireless<br/>footswitch facing the console:</p><ul style=\"list-style-type:disc;\"><li><p style=\"line-height:120%;font-size:25pt;\">Press and hold the button<br/>between 3 and 6 seconds</p></li></ul>")
    test.compare(str(waitForObjectExists(names.wirelessPedalPairingScreen_lbAdditionalText_QLabel).text), "<ul style=\"list-style-type:disc;\"><li><p style=\"font-size:25pt;\">Release the button</p></li><li><p style=\"font-size:25pt;\">Press Continue</p></li></ul>")
    test.compare(str(waitForObjectExists(names.wirelessPedalPairingScreen_pbContinue_QToolButton).text), "Continue")
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3))
    test.compare(str(waitForObjectExists(names.wirelessPedalPairingScreen_lbStepInstructionText_QLabel).text), "Wireless footswitch is paired successfully!")
    test.compare(str(waitForObjectExists(names.wirelessPedalPairingScreen_pbContinue_QToolButton).text), "Unpair Wireless Footswitch")
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_15).text), "Settings > Wireless Footswitch")