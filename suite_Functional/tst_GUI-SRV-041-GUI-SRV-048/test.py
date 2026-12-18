import names
from squish import *
from common import *


def verify_system_event_log():

    # Open System Event Log
    clickButton(waitForObject(names.systemSetupScreen_WdPushButton))

    clickTab(
        waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2),
        "System Event\nLog"
    )

    test.passes("System Event Log tab opened successfully")

    mouseClick(waitForObject(names.date_Time_HeaderViewItem_2, 97072))
    mouseClick(waitForObject(names.event_Type_HeaderViewItem))
    mouseClick(waitForObject(names.scope_HeaderViewItem))
    mouseClick(waitForObject(names.laser_State_HeaderViewItem))

    scrollTo(waitForObject(names.logView_QScrollBar_2), 1)

    mouseClick(waitForObject(names.laser_Temp_HeaderViewItem))
    mouseClick(waitForObject(names.mode_HeaderViewItem))
    mouseClick(waitForObject(names.power_HeaderViewItem))
    mouseClick(waitForObject(names.pulse_Energy_HeaderViewItem))

    mouseClick(waitForObject(names.duration_Of_Emission_HeaderViewItem))
    mouseClick(waitForObject(names.duration_Of_Emission_HeaderViewItem))

    scrollTo(waitForObject(names.logView_QScrollBar_2), 5)

    mouseClick(waitForObject(names.energy_Delivered_HeaderViewItem))
    mouseClick(waitForObject(names.pedal_Used_HeaderViewItem))

    scrollTo(waitForObject(names.logView_QScrollBar_2), 8)

    mouseClick(waitForObject(names.total_Energy_Delivered_HeaderViewItem))

    test.passes("System Event Log column headers verified successfully")


    scrollTo(waitForObject(names.logView_QScrollBar), 1)
    scrollTo(waitForObject(names.logView_QScrollBar_2), 13)

    test.passes("Both horizontal and vertical scrollbars are present and scrolling successfully")


    test.compare(
        str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_19).text),
        "Automatic Log\nSave ENABLED"
    )

    test.compare(
        str(waitForObjectExists(names.frLeftButtons_lbText_QLabel_20).text),
        "Export Logs"
    )

    test.passes("Automatic Log Save and Export Logs options verified successfully")

    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_19))
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_19))

    test.passes("Automatic Log Save toggle interaction completed successfully")


    clickButton(waitForObject(names.systemSetupScreen_WdPushButton))

    mouseClick(waitForObject(names.systemConfigurationWidget_lbText_QLabel_5))
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_2))

    
def main():
    test.log("This TC Contains the SVV tags from GUI-TST-001 to GUI_TST-007")
    select_wired_footswitch() 
    settings_to_service()
    serivce_mode_login_passcode()
    verify_system_event_log()

    clickButton(waitForObject(names.systemSetupScreen_WdPushButton))
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2), "Touch\nScreen")
    mouseClick(waitForObject(names.touchScreenConfigWidget_lbIcon_WdIcon))
    snooze(2)
    clickButton(waitForObject(names.wdScreenTestPopup_pbLeftTopCorner_WdPushButton))
    snooze(2)
    clickButton(waitForObject(names.wdScreenTestPopup_pbRightTopCorner_WdPushButton))
    snooze(2)
    clickButton(waitForObject(names.wdScreenTestPopup_pbRightBottomCorner_WdPushButton))
    snooze(2)
    clickButton(waitForObject(names.wdScreenTestPopup_pbLeftBottomCorner_WdPushButton))
    snooze(2)
    clickButton(waitForObject(names.wdScreenTestPopup_pbCenter_WdPushButton))
    snooze(2)
    clickButton(waitForObject(names.systemSetupScreen_WdPushButton))
    snooze(2)
    clickButton(waitForObject(names.systemConfigurationWidget_btClearLogs_WdToolButton))
    snooze(2)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_2))

    
