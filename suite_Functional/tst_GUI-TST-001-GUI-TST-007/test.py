
# -*- coding: utf-8 -*-

import names
from squish import *
from common import *

def main():
    test.log("This TC Contains the SVV tags from GUI-TST-001 to GUI_TST-007")
    select_wired_footswitch() 
    settings_to_service()
    serivce_mode_login_passcode()
    
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2), "System\nChecks")
    test.compare(str(waitForObjectExists(names.stackedWidget_lbText_QLabel_2).text), "System\nTest    ")
    test.compare(str(waitForObjectExists(names.systemChecksWidget_text_QLabel).text), "Emergency Off")
    test.compare(str(waitForObjectExists(names.systemChecksWidget_text_QLabel_2).text), "Remote Interlock")
    test.compare(str(waitForObjectExists(names.systemChecksWidget_text_QLabel_3).text), "Window Sense 1")
    test.compare(str(waitForObjectExists(names.systemChecksWidget_text_QLabel_4).text), "Window Sense 2")
    test.compare(str(waitForObjectExists(names.systemChecksWidget_text_QLabel_5).text), "Left Pedal 1")
    test.compare(str(waitForObjectExists(names.systemChecksWidget_text_QLabel_6).text), "Left Pedal 2")
    test.compare(str(waitForObjectExists(names.systemChecksWidget_text_QLabel_7).text), "Middle Pedal")
    test.compare(str(waitForObjectExists(names.systemChecksWidget_text_QLabel_8).text), "Wired Pedal")
    test.compare(str(waitForObjectExists(names.systemChecksWidget_text_QLabel_9).text), "Right Pedal 1")
    test.compare(str(waitForObjectExists(names.systemChecksWidget_text_QLabel_13).text), "Right Pedal 2")
    test.compare(str(waitForObjectExists(names.systemChecksWidget_text_QLabel_10).text), "RFID")
    test.compare(str(waitForObjectExists(names.systemChecksWidget_text_QLabel_11).text), "Fiber Sense 1")
    test.compare(str(waitForObjectExists(names.systemChecksWidget_text_QLabel_12).text), "Fiber Sense 2")
    test.fail("The System Test screen does not contain a Home/Back button. Also, Error State cannot be created and fiber cannot be inserted because this is an emulator.")

    
