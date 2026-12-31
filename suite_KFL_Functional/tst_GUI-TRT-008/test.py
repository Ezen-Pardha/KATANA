# -*- coding: utf-8 -*-

import names
from common import *
def verify_pulse_mode_and_treatment():

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))

    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).objectName), "text")
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).text), "Left: Select Mode")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))
    

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon_2))

    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).objectName), "text")
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_4).text), "Right: Select Mode")


    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_8))
    mouseClick(waitForObject(names.treatmentScreen_lbText_QLabel, 43566))

    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_6).objectName), "text")
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_6).text), "Set Up Treatment")

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon))

    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).objectName), "text")
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text), "Home")

    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel))
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_4))

    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).objectName), "text")
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text), "Home")

    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel))

    clickButton(waitForObject(names.treatmentScreen_Ready_WdPushButton))
    clickButton(waitForObject(names.treatmentScreen_emuLeftButton_QToolButton))
    snooze(2)
    clickButton(waitForObject(names.treatmentScreen_emuLeftButton_QToolButton))
    snooze(2)
    clickButton(waitForObject(names.treatmentScreen_emuRightButton_QToolButton))
    snooze(2)
    clickButton(waitForObject(names.treatmentScreen_emuRightButton_QToolButton))
    snooze(2)
    
    actual_laser_time = str(waitForObjectExists(names.treatmentScreen_totalLaserTime_QLabel).text).strip()

    if actual_laser_time.startswith("Total Laser Time"):
        test.passes("Program displays the Total Laser Time: " + actual_laser_time)
    else:
        test.fail("Total Laser Time verification failed. Actual: " + actual_laser_time)

    test.compare(str(waitForObjectExists(names.treatmentScreen_totalLaserTime_QLabel).objectName), "totalLaserTime")


    clickButton(waitForObject(names.treatmentScreen_Standby_WdPushButton))
    mouseClick(waitForObject(names.treatmentScreen_lbIcon_WdIcon_2))

    test.compare(str(waitForObjectExists(names.treatmentScreen_totalLaserTime_QLabel).objectName), "totalLaserTime")
    test.compare(str(waitForObjectExists(names.treatmentScreen_totalLaserTime_QLabel).text), "Total Laser Time 0:00 mm:ss")

    mouseClick(waitForObject(names.pulseModeWidget_lbIcon_WdIcon))

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_6))


    clickButton(waitForObject(names.wdPulseEnergyPickerWheel_btIncrease_WdPushButton))
    mouseClick(waitForObject(names.treatmentScreen_lbText_QLabel))
    
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdOutlinedLabel))

    
def main():
    test.log("This TC contains SVV tags from GUI-TRT-008 to GUI-TRT-016")
    select_wired_footswitch()
    navigate_to_lithotripsy_renal_stone()
    verify_pulse_mode_and_treatment()



