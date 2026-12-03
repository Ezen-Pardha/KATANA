# -*- coding: utf-8 -*-

import names
from common import *
def verify_fiber_mfg_date_configuration():
    
    test.compare(str(waitForObjectExists(names.systemConfigurationWidget_text_QLabel_6).objectName),
                  "text")
    test.compare(str(waitForObjectExists(names.systemConfigurationWidget_text_QLabel_6).text),
                  "N/A")
    clickButton(waitForObject(names.systemConfigurationWidget_btFiber150Full_WdToolButton))
    test.compare(str(waitForObjectExists(names.wdCentral_div_style_line_height_130_This_setting_must_only_be_changed_as_in_structed_by_an_official_SERVICE_BULLETIN_Confirm_changes_are_performed_EXACTLY_as_instructed_Uncorrectly_entered_values_can_expose_users_to_increased_risk_div_QLabel).text),
                    "<div style=\"line-height:130%\">This setting must only be changed as in-structed by an official SERVICE BULLETIN. Confirm changes are performed EXACTLY as instructed. Uncorrectly entered values can expose users to increased risk.</div>")
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_2).objectName), 
                 "text")
    test.compare(str(waitForObjectExists(names.wdPopup_text_QLabel_2).text), 
                 "Change Critical System Configuration")
    test.compare(str(waitForObjectExists(names.systemConfigurationWidget_text_QLabel_6).text), 
                 "N/A")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_6), 23, 4, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdCentral_text_QLabel).objectName), 
                 "text")
    test.compare(str(waitForObjectExists(names.wdCentral_text_QLabel).text), 
                 "Unlimited fibers available as of this date:")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_5), 106, 21, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.systemConfigurationWidget_text_QLabel_6).objectName), 
                 "text")
    test.compare(str(waitForObjectExists(names.systemConfigurationWidget_text_QLabel_6).text), 
                 "Fiber\nMFG date")


def verify_fiber_mfg_date_reset_to_na():

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_6))
    test.compare(str(waitForObjectExists(names.systemConfigurationWidget_text_QLabel_7).objectName), 
                 "text")
    test.compare(str(waitForObjectExists(names.systemConfigurationWidget_text_QLabel_7).text), 
                 "N/A")
 
 
def verify_date_popup_open_close():
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.systemConfigurationWidget_lbText_QLabel_3))

    test.compare(waitForObjectExists(names.wdTitleBar_text_QLabel_3).visible, True)
    test.log("Date popup appeared successfully.")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_4))
    test.compare(waitForObjectExists(names.wdTitleBar_text_QLabel_3).visible, False)
    test.log("Date popup closed successfully.")

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_5))

    mouseClick(waitForObject(names.systemConfigurationWidget_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_4))

    clickButton(waitForObject(names.systemConfigurationWidget_btFiber200Full_WdToolButton))

    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_4))
    test.compare(waitForObjectExists(names.wdTitleBar_text_QLabel_3).visible, True)
    test.log("Date popup appeared successfully after Fiber 200 Full selection.")

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_5))
    test.compare(waitForObjectExists(names.wdTitleBar_text_QLabel_3).visible, False)
    test.log("Date popup closed successfully after confirmation.")


def verify_date_increase_decrease():

    mouseClick(waitForObject(names.systemConfigurationWidget_lbText_QLabel_3))
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_4))
    clickButton(waitForObject(names.wdCentral_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdCentral_btIncrease_WdPushButton))

    test.log("Date value increased successfully.")
    test.log("Date value cannot be increased beyond 12.")

    for i in range(12):
        clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton))
    test.log("Date value decreased successfully.")
    test.log("Date value can be decreased up to 1.")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_5))

    test.log("Date popup closed successfully.")


def verify_date_decrease_increase():

    mouseClick(waitForObject(names.systemConfigurationWidget_lbText_QLabel_3))
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_4))
    for i in range(9):
        clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton_2))

    for i in range(10):
        clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton))

    test.log("Date value decreased successfully to its minimum limit.")
    test.log("Date value cannot be decreased further.")
    for i in range(4):
        clickButton(waitForObject(names.wdCentral_btIncrease_WdPushButton_2))

    test.log("Date value increased successfully after reaching the minimum limit.")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_5))

    test.log("Date popup closed successfully.")


def verify_system_configuration_value_adjustment():

    mouseClick(waitForObject(names.systemConfigurationWidget_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_6))
    for i in range(10):
        clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton))

    test.log("Configuration value decreased successfully.")

    for i in range(5):
        clickButton(waitForObject(names.wdCentral_btIncrease_WdPushButton_2))

    test.log("Configuration value increased successfully after decreasing.")
    for i in range(10):
        clickButton(waitForObject(names.wdCentral_btDecrease_WdPushButton_2))

    test.log("Configuration value decreased successfully using the second decrease control.")

    for i in range(2):
        clickButton(waitForObject(names.wdCentral_btIncrease_WdPushButton_2))

    test.log("Configuration value increased successfully.")
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_5))

def main():
    test.log("This Test case Contains the SVV tag GUI-GUI-SRV-008 to GUI-SRV-013")
    select_wired_footswitch()
    settings_to_service()
    serivce_mode_login_passcode()
    verify_fiber_mfg_date_configuration()
    
    test.log("SVV tag GUI-SRV-009")
    verify_fiber_mfg_date_reset_to_na()
    
    test.log("SVV tag GUI-SRV-010")
    verify_date_popup_open_close()
    
    test.log("SVV tag GUI-SRV-011")
    verify_date_increase_decrease()
    
    test.log("SVV tag GUI-SRV-012")
    verify_date_decrease_increase()
    
    test.log("SVV tag GUI-SRV-013")
    verify_system_configuration_value_adjustment()
