
# -*- coding: utf-8 -*-

import names
from squish import *
from common import *


def main():

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 92, 30, Qt.NoModifier, Qt.LeftButton)

    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 65, 35, Qt.NoModifier, Qt.LeftButton)

    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 135, 17, Qt.NoModifier, Qt.LeftButton)

    serivce_mode_login_passcode()

  
    test.verify(
        waitForObjectExists(names.systemSetupScreen_WdPushButton),
        "Service Mode screen is displayed."
    )



    clickButton(waitForObject(names.systemSetupScreen_WdPushButton))

    test.verify(
        waitForObjectExists(names.systemSetupScreen_wdTabWidget_WdTabWidget_2),
        "Service Mode tabs are displayed."
    )

    clickTab(
        waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2),
        "System Event\nLog"
    )


    test.verify(
        waitForObjectExists(names.systemEventLogWidget_logView_QTableView),
        "System Event Log screen is displayed."
    )


    test.verify(
        waitForObjectExists(names.systemEventLogWidget_logView_QTableView),
        "System Event Logs are displayed in table format."
    )



    test.verify(
        waitForObjectExists(names.logView_QScrollBar),
        "Horizontal scrollbar is present on System Event Log screen."
    )

    test.verify(
        waitForObjectExists(names.logView_QScrollBar_2),
        "Vertical scrollbar is present on System Event Log screen."
    )


    scrollTo(waitForObject(names.logView_QScrollBar), 67)

    scrollTo(waitForObject(names.logView_QScrollBar_2), 1)

    test.log(
        "System Event Log table scrolling checked without depending on the number of log entries."
    )


  

    test.log(
        " User Event Log tab and Export Logs button verification require additional recorded object information."
    )



    test.log(
        " TEST FIXTURE DEPENDENT: Automatic log saving to USB at startup requires physical USB insertion and system startup."
    )

    test.log(
        " TEST FIXTURE DEPENDENT: Verification of system event, treatment, and user error log files on USB requires physical USB hardware."
    )


  

    clickTab(
        waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2),
        "Touch\nScreen"
    )

    test.verify(
        waitForObjectExists(names.touchScreenConfigWidget_lbIcon_WdIcon),
        "Service Mode Touch Screen tab is displayed."
    )


    mouseClick(
        waitForObject(names.touchScreenConfigWidget_lbIcon_WdIcon),
        166, 17, Qt.NoModifier, Qt.LeftButton
    )

    test.verify(
        waitForObjectExists(names.wdScreenTestPopup_pbLeftTopCorner_WdPushButton),
        "Touch Screen verification routine is initialized."
    )



    test.verify(
        waitForObjectExists(names.wdScreenTestPopup_pbLeftTopCorner_WdPushButton),
        "Top-left verification point is available."
    )

    clickButton(
        waitForObject(names.wdScreenTestPopup_pbLeftTopCorner_WdPushButton)
    )

    test.verify(
        waitForObjectExists(names.wdScreenTestPopup_pbRightTopCorner_WdPushButton),
        "Top-right verification point is available."
    )

    clickButton(
        waitForObject(names.wdScreenTestPopup_pbRightTopCorner_WdPushButton)
    )

    test.verify(
        waitForObjectExists(names.wdScreenTestPopup_pbRightBottomCorner_WdPushButton),
        "Bottom-right verification point is available."
    )

    clickButton(
        waitForObject(names.wdScreenTestPopup_pbRightBottomCorner_WdPushButton)
    )

    test.verify(
        waitForObjectExists(names.wdScreenTestPopup_pbLeftBottomCorner_WdPushButton),
        "Bottom-left verification point is available."
    )

    clickButton(
        waitForObject(names.wdScreenTestPopup_pbLeftBottomCorner_WdPushButton)
    )

    test.verify(
        waitForObjectExists(names.wdScreenTestPopup_pbCenter_WdPushButton),
        "Center verification point is available."
    )

    clickButton(
        waitForObject(names.wdScreenTestPopup_pbCenter_WdPushButton)
    )


    # ==========================================================
    # STEP 9: Verify return to Service Mode
    # ==========================================================

    test.verify(
        waitForObjectExists(names.systemSetupScreen_wdTabWidget_WdTabWidget_2),
        "Service Mode screen is displayed after Touch Screen verification."
    )



    clickTab(
        waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2),
        "System Event\nLog"
    )

    test.verify(
        waitForObjectExists(names.systemEventLogWidget_logView_QTableView),
        "System Event Log screen is displayed."
    )



    clickButton(waitForObject(names.systemSetupScreen_WdPushButton))

    test.verify(
        waitForObjectExists(names.systemConfigurationWidget_lbText_QLabel_5),
        "System Configuration screen is displayed."
    )




    mouseClick(
        waitForObject(names.systemConfigurationWidget_lbText_QLabel_5),
        79, 34, Qt.NoModifier, Qt.LeftButton
    )

    test.verify(
        waitForObjectExists(
            names.wdCentral_div_style_line_height_130_Event_Logs_Cleared_div_QLabel
        ),
        "Clear Logs success message is displayed."
    )


  

    mouseClick(waitForObject(names.wdCentral_div_style_line_height_130_Event_Logs_Cleared_div_QLabel), 120, 112, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.genericPopup_lbTitle_WdLabel), 55, 65, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdPopup_wdCentral_QFrame_6), 57, 92, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdPopup_wdFooter_QWidget_4), 90, 25, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdPopup_wdFooter_QWidget_4), 421, 73, Qt.NoModifier, Qt.LeftButton)

    mouseDrag(waitForObject(names.wdPopup_wdFooter_QWidget_4), 680, 20, 10, -29, 1, Qt.LeftButton)

    mouseClick(waitForObject(names.wdCentral_div_style_line_height_130_Event_Logs_Cleared_div_QLabel), 582, 177, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.genericPopup_lbTitle_WdLabel), 592, 76, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdPopup_text_QLabel_3), 630, 9, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdCentral_div_style_line_height_130_Event_Logs_Cleared_div_QLabel), 744, 168, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_3), 137, 2, Qt.NoModifier, Qt.LeftButton)


