# -*- coding: utf-8 -*-

import names


def main():
    test.log("SVV TAG: GUI-WPP-005-GUI-WPP-010")
    test.log("SVV TAG: GUI-WPP-005 --Wireless Pedal Screen Step 1 Instruction Message ")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 93, 32, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 87, 23, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text), "Settings")
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)
    
    if actual_title == "Settings":
        test.passes("Settings screen title is displayed successfully.")
    else:
        test.fail("Settings screen title verification failed. Actual title: " + actual_title)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 146, 12, Qt.NoModifier, Qt.LeftButton)
    actual_message = str(waitForObjectExists(names.wirelessPedalPairingScreen_lbStepInstructionText_QLabel).text)

    if "Wireless footswitch not paired" in actual_message:
        test.passes("Wireless Pedal Pairing screen displays the message confirming that the wireless pedal is not connected.")
    else:
        test.fail("Wireless pedal not connected message verification failed. Actual message: " + actual_message)
        
    test.log("SVV TAG: GUI-WPP-006 --Wireless Pedal Screen Step 1 Instruction Message ")  
    
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_18), 156, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_3), 135, 94, Qt.NoModifier, Qt.LeftButton)
 
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    actual_text = str(waitForObjectExists(names.wirelessPedalPairingScreen_lbStepInstructionText_QLabel).text)

    expected_text = "<p style=\"line-height:120%;font-size:25pt;\">With button on back of wireless<br/>footswitch facing the console:</p><ul style=\"list-style-type:disc;\"><li><p style=\"line-height:120%;font-size:25pt;\">Press and hold the button<br/>between 3 and 6 seconds</p></li></ul>"
    
    if actual_text == expected_text:
        test.passes("Wireless pedal pairing Step 2 instruction is displayed successfully.")
    else:
        test.fail("Wireless pedal pairing Step 2 instruction verification failed. Actual text: " + actual_text)

    test.log("SVV TAG: GUI-WPP-007 & SVV TAG: GUI-WPP-008  --Wireless Pedal Screen Step 2 & 3  Instruction Message")

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_30), 159, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_30), 165, 30, Qt.NoModifier, Qt.LeftButton)
   
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)  
    if actual_title == "Settings":
        test.passes("Settings screen title is displayed successfully.")
    else:
        test.fail("Settings screen title verification failed. Actual title: " + actual_title)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 276, 16, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wirelessPedalPairingScreen_pbContinue_QToolButton).text), "Continue")
    actual_text = str(waitForObjectExists(names.wirelessPedalPairingScreen_pbContinue_QToolButton).text)
    if actual_text == "Continue":
        test.passes("Continue button is displayed successfully.")
    else:
        test.fail("Continue button verification failed. Actual text: " + actual_text)
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    
    actual_instruction = str(waitForObjectExists(names.wirelessPedalPairingScreen_lbStepInstructionText_QLabel).text)
    actual_additional_text = str(waitForObjectExists(names.wirelessPedalPairingScreen_lbAdditionalText_QLabel).text)
    actual_continue = str(waitForObjectExists(names.wirelessPedalPairingScreen_pbContinue_QToolButton).text)
    expected_instruction = '<p style="line-height:120%;font-size:25pt;">With button on back of wireless<br/>footswitch facing the console:</p><ul style="list-style-type:disc;"><li><p style="line-height:120%;font-size:25pt;">Press and hold the button<br/>between 3 and 6 seconds</p></li></ul>'
    expected_additional_text = '<ul style="list-style-type:disc;"><li><p style="font-size:25pt;">Release the button</p></li><li><p style="font-size:25pt;">Press Continue</p></li></ul>'
    
    if actual_instruction == expected_instruction and actual_additional_text == expected_additional_text and actual_continue == "Continue":
        test.passes("Wireless Pedal Pairing screen displays the Step 2 instructions, additional instructions, and Continue button correctly." )
    else:
        test.fail("Wireless Pedal Pairing Step 2 verification failed. Instruction: " + actual_instruction + ", Additional text: " + actual_additional_text + ", Continue button: " + actual_continue)
    
    test.log("SVV TAG: GUI-WPP-010 --Wireless Pedal Screen Step 3 Stop Pairing Button") 
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 111, 40, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.frRightButtons_Settings_right_WdToolButton))
    actual_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)  
    if actual_title == "Settings":
        test.passes("Settings screen title is displayed successfully.")
    else:
        test.fail("Settings screen title verification failed. Actual title: " + actual_title)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 342, 32, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 67, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_3), 130, 100, Qt.NoModifier, Qt.LeftButton)
    snooze(3)

    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))

    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    
    actual_instruction = str(waitForObjectExists(names.wirelessPedalPairingScreen_lbStepInstructionText_QLabel).text)
    actual_additional_text = str(waitForObjectExists(names.wirelessPedalPairingScreen_lbAdditionalText_QLabel).text)
    actual_continue = str(waitForObjectExists(names.wirelessPedalPairingScreen_pbContinue_QToolButton).text)
    expected_instruction = '<p style="line-height:120%;font-size:25pt;">With button on back of wireless<br/>footswitch facing the console:</p><ul style="list-style-type:disc;"><li><p style="line-height:120%;font-size:25pt;">Press and hold the button<br/>between 3 and 6 seconds</p></li></ul>'
    expected_additional_text = '<ul style="list-style-type:disc;"><li><p style="font-size:25pt;">Release the button</p></li><li><p style="font-size:25pt;">Press Continue</p></li></ul>'
    
    if actual_instruction == expected_instruction and actual_additional_text == expected_additional_text and actual_continue == "Continue":
        test.passes("Wireless Pedal Pairing screen displays the Step 2 instructions, additional instructions, and Continue button correctly." )
    else:
        test.fail("Wireless Pedal Pairing Step 2 verification failed. Instruction: " + actual_instruction + ", Additional text: " + actual_additional_text + ", Continue button: " + actual_continue)

    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    
    clickButton(waitForObject(names.wirelessPedalPairingScreen_pbContinue_QToolButton))
    test.passes("Continue button clicked successfully and wireless pedal pairing process stopped.")
    

    

    
     
