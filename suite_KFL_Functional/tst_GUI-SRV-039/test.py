# -*- coding: utf-8 -*-

import names
from common import *

def main():
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon, 56458), 52, 40, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 90, 13, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_3), 167, 12, Qt.NoModifier, Qt.LeftButton)
    serivce_mode_login_passcode()
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2), "Software\nUpdate")
    tab_widget = waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2)
    selected_tab = str(tab_widget.tabText(tab_widget.currentIndex))
    
    if selected_tab == "Software\nUpdate":
        test.passes("Software Update tab is selected successfully under System Setup.")
    else:
        test.fail("Software Update tab selection failed. Actual tab: " + selected_tab)
    
    kernel_label = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_3).text)
    factory_procedures_label = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_8).text)
    
    if kernel_label == "Kernel:" and factory_procedures_label == "Factory<br>Procedures:":
        test.passes("Kernel: and Factory Procedures: labels are displayed correctly on the Software Update screen.")
    else:
        test.fail("Kernel: Factory Procedures label verification failed. Actual labels: " + kernel_label + " " + factory_procedures_label)

    factory_procedures_label = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_8).text)
    factory_procedures_version = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_9).text)
    
    if factory_procedures_label == "Factory<br>Procedures:" and factory_procedures_version.strip() != "":
        test.passes("Factory Procedures version is displayed successfully on the Software Update screen. Displayed version: " + factory_procedures_version)
    else:
        test.fail("Factory Procedures version verification failed. Label: " + factory_procedures_label + ", Version: " + factory_procedures_version)
