
# -*- coding: utf-8 -*-

import names


def main():

   
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 47, 19, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2, 30348), 98, 8, Qt.NoModifier, Qt.LeftButton)

    
    test.compare(str(waitForObjectExists(names.wdScrollArea_lbText_WdLabel_3).text),"Wireless Pedal","Verify Settings screen displays: Wireless Pedal")


    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 108, 4, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_HomeScreen), 546, 359, Qt.NoModifier, Qt.LeftButton)

   
    test.compare(
        waitForObjectExists(names.homeScreen_HomeScreen).visible,
        True,
        "Verify application navigates to Home screen"
    )

  
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 36, 1, Qt.NoModifier, Qt.LeftButton)

    test.compare(
        str(waitForObjectExists(names.wdScrollArea_lbText_WdLabel_3).text),
        "Wireless Pedal",
        "Verify Wireless Pedal option is displayed in Settings"
    )

  
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_3), 169, 87, Qt.NoModifier, Qt.LeftButton)

 
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))

    
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 48, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 76, 34, Qt.NoModifier, Qt.LeftButton)

   
    test.compare(
        str(waitForObjectExists(names.wirelessPedalPairingScreen_lbStepInstructionText_QLabel).text),
        "Wireless footswitch is paired successfully!",
        "Verify paired-successfully message"
    )

    
    test.compare(
        str(waitForObjectExists(names.wirelessPedalPairingScreen_pbContinue_QToolButton).text),
        "Unpair Wireless Footswitch",
        "Verify Unpair Wireless Footswitch button"
    )

   
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
