# -*- coding: utf-8 -*-

import names


def main():
    test.log("GUI-LNG-001-GUI-LNG-002")
    test.log("SVV TAG: GUI-LNG-001 Language Setting Screen")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 67, 24, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 102, 14, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)
    
    if Object == "Settings":
        test.passes("Main Settings screen is displayed.")
    else:
        test.fail("Main Settings screen is not displayed.")
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_4), 168, 104, Qt.NoModifier, Qt.LeftButton)

    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_23).text)

    if Object == "Settings > Language":
        test.passes("Language page is displayed and verified.")
    else:
        test.fail("Language page is not displayed.")
     
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_22), 130, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_15), 135, 7, Qt.NoModifier, Qt.LeftButton)
    
    test.log("SVV TAG: GUI-LNG-002 Page Navigation Buttons on the Language Selection Screen.")
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 86, 17, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_2).text)
    
    if Object == "Settings":
        test.passes("Main Settings screen is displayed.")
    else:
        test.fail("Main Settings screen is not displayed.")
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6), 199, 27, Qt.NoModifier, Qt.LeftButton)
    Object = str(waitForObjectExists(names.wdTitleBar_text_QLabel_13).text)

    if Object == "Settings > Language":
        test.passes("Language page is displayed and verified.")
    else:
        test.fail("Language page is not displayed.")
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_4))
    Object = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel_4).text)

    if Object == "2/3":
        test.passes("Page number is displayed correctly as 2/3.")
    else:
        test.fail("Page number is incorrect. Expected 2/2, but found: " + Object)
    
    clickButton(waitForObject(names.wdScrollArea_btUpArrow_WdPushButton_4))
    
    Object = str(waitForObjectExists(names.wdScrollArea_lbPages_QLabel_4).text)

    if Object == "1/3":
        test.passes("Page number is displayed correctly as 1/2.")
    else:
        test.fail("Page number is incorrect. Expected 1/2, but found: " + Object)
   
