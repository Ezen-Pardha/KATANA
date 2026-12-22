# -*- coding: utf-8 -*-

import names
from common import *
def main():
    test.log("This TC Contains the SVV tag from GEN-FEA-011")
    select_wired_footswitch()

    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_5))
    snooze(2)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel).text), "Manual")

    test.compare(str(waitForObjectExists(names.treatmentScreen_text_QLabel).text), "Left Pedal")
    test.compare(str(waitForObjectExists(names.treatmentScreen_text_QLabel_5).text), "Right Pedal")
    test.compare(str(waitForObjectExists(names.treatmentScreen_text_QLabel_6).text), "Left")
    test.compare(str(waitForObjectExists(names.treatmentScreen_lbSide_WdLabel).text), "Right")
    test.compare(str(waitForObjectExists(names.treatmentScreen_totalEnergy_QLabel).text), "Total Energy 0.000 kJ")
    test.compare(str(waitForObjectExists(names.treatmentScreen_totalLaserTime_QLabel).text), "Total Laser Time 0:00 mm:ss")
    test.compare(str(waitForObjectExists(names.treatmentScreen_lbText_QLabel).text), "Back")
    test.compare(str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_2).text), "Home")
    test.compare(str(waitForObjectExists(names.treatmentScreen_lbText_QLabel_3).text), "Aiming")
    test.compare(str(waitForObjectExists(names.treatmentScreen_Standby_WdPushButton).text), "Standby")
    test.compare(str(waitForObjectExists(names.treatmentScreen_Ready_WdPushButton).text), "Ready")
    test.compare(str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel).text), "Peak\nPower")
    test.compare(str(waitForObjectExists(names.pulseModeWidget_lbText_QLabel_4).text), "Peak\nPower")
