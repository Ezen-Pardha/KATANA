
# -*- coding: utf-8 -*-

import names
from common import *

def main():
    test.log("This TC contains the Tags from GEN-FEA-004-GEN-FEA-005")
    select_wired_footswitch()
    settings_to_service()
    serivce_mode_login_passcode()

    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2), "System\nChecks")

    mouseClick(waitForObject(names.stackedWidget_lbText_QLabel_2))
    snooze(65)
    
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_10).text), "System Test")
    test.compare(str(waitForObjectExists(names.wdPopup_lbText_QLabel_25).text), "OK")

    test.compare(
        str(waitForObjectExists(names.wdCentral_div_style_line_height_130_System_Test_Timeout_div_QLabel_2).text)
        .replace('<div style="line-height:130%">', '')
        .replace('</div>', '')
        .strip(),
        "System Test Timeout."
    )

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_20))

    test.compare(
        str(waitForObjectExists(names.stackedWidget_text_QLabel).text),
        "Last System Test:"
    )

    first_date = str(waitForObjectExists(names.stackedWidget_text_QLabel_2).text).strip()

    test.verify(first_date != "", "Last System Test date is displayed: " + first_date)

    try:
        context = currentApplicationContext()
        context.detach()
        snooze(3)
        test.log("AUT context detached")

    except Exception as error:
        test.log("Error while closing AUT: " + str(error))

    startApplication("katana")

    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))

    settings_to_service()
    serivce_mode_login_passcode()

    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2), "System\nChecks")

    test.compare(
        str(waitForObjectExists(names.stackedWidget_text_QLabel).text),
        "Last System Test:"
    )

    second_date = str(waitForObjectExists(names.stackedWidget_text_QLabel_2).text).strip()
    test.verify(second_date != "", "Last System Test date after restart: " + second_date)

    test.compare(
        second_date,
        first_date,
        "Last System Test date remains unchanged after application restart"
    )
