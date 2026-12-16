# -*- coding: utf-8 -*-

import names


def main():

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 130, 40, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 75, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 132, 5, Qt.NoModifier, Qt.LeftButton)

    test.compare(
        str(waitForObjectExists(names.wirelessPedalPairingScreen_pbContinue_QToolButton).text),
        "Continue",
        "Verified text: Continue"
    )

    test.compare(
        str(waitForObjectExists(names.wirelessPedalPairingScreen_lbStepInstructionText_QLabel).text),
        'Wireless footswitch not paired. To pair, hold it in the upside down within 1 foot of the console front panel and press "Continue".',
        'Verified text: Wireless footswitch not paired. To pair, hold it in the upside down within 1 foot of the console front panel and press "Continue".'
    )


    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))

    test.compare(
        str(waitForObjectExists(names.wirelessPedalPairingScreen_lbStepInstructionText_QLabel).text),
        '<p style="line-height:120%;font-size:25pt;">With button on back of wireless<br/>footswitch facing the console:</p><ul style="list-style-type:disc;"><li><p style="line-height:120%;font-size:25pt;">Press and hold the button<br/>between 3 and 6 seconds</p></li></ul>',
        'Verified text: With button on back of wireless footswitch facing the console: Press and hold the button between 3 and 6 seconds'
    )

   
    test.compare(
        str(waitForObjectExists(names.wirelessPedalPairingScreen_lbAdditionalText_QLabel).text),
        '<ul style="list-style-type:disc;"><li><p style="font-size:25pt;">Release the button</p></li><li><p style="font-size:25pt;">Press Continue</p></li></ul>',
        'Verified text: Release the button; Press Continue'
    )

    test.compare(
        str(waitForObjectExists(names.wirelessPedalPairingScreen_pbContinue_QToolButton).text),
        "Continue",
        "Verified text: Continue"
    )

    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
 
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 95, 31, Qt.NoModifier, Qt.LeftButton)

    test.compare(
        str(waitForObjectExists(names.wdScrollArea_lbText_WdLabel_3).text),
        "Wireless Pedal",
        "Verified text: Wireless Pedal"
    )

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 125, 0, Qt.NoModifier, Qt.LeftButton)

    test.compare(
        str(waitForObjectExists(names.wirelessPedalPairingScreen_lbStepInstructionText_QLabel).text),
        "Wireless footswitch is paired successfully!",
        "Verified text: Wireless footswitch is paired successfully!"
    )