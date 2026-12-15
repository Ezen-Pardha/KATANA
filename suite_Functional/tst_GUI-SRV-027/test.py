# -*- coding: utf-8 -*-

import names
from common import *

def main():
    test.log("SVV TAG: GUI-SRV-027  Service mode Application version displayed")
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel), 133, 3, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton, 101130))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 83, 10, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_3), 260, 85, Qt.NoModifier, Qt.LeftButton)
    serivce_mode_login_passcode()
    clickTab(waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2, 87214), "Software\nUpdate")
    tab_widget = waitForObject(names.systemSetupScreen_wdTabWidget_WdTabWidget_2)
    selected_tab = str(tab_widget.tabText(tab_widget.currentIndex))
    
    if selected_tab == "Software\nUpdate":
        test.passes("Software Update tab is selected successfully under System Setup.")
    else:
        test.fail("Software Update tab selection failed. Actual tab: " + selected_tab)

    test.compare(str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel).text), "Application:")
    test.compare(str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_2).text), "1.1.0")
    application_label = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel).text)
    application_version = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_2).text)
    
    if application_label == "Application:" and application_version == "1.1.0":
        test.passes("Application: 1.1.0 is displayed correctly on the Software Update screen.")
    else:
        test.fail("Application version verification failed. Actual label: " + application_label + ", Actual version: " + application_version)

    factory_procedures_label = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_8).text)
    factory_procedures_version = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_9).text)
    
    if factory_procedures_label == "Factory<br>Procedures:" and factory_procedures_version.strip() != "":
        test.passes("Factory Procedures version is displayed successfully on the Software Update screen. Displayed version: " + factory_procedures_version)
    else:
        test.fail("Factory Procedures version verification failed. Label: " + factory_procedures_label + ", Version: " + factory_procedures_version)

    test.log("SVV TAG: GUI-SRV-029 Service Mode Kernel Version Displayed")
    
    kernel_label = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_3).text)
    kernel_value = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_5).text).strip()
    

    if "Kernel:" in kernel_label and kernel_value == "unknown":
        test.passes("Kernel: " + kernel_value)
    else:
        test.fail("Kernel version verification Failed. Actual: " + kernel_value)

    test.log("SVV TAG: GUI-SRV-029 Service Mode Device Tree Version Displayed")
    device_tree_label = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_4).text)
    device_tree_version = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_6).text)
    
    if device_tree_label == "Device<br>tree:" and device_tree_version == "unknown":
        test.passes("Device tree: unknown is displayed correctly on the Software Update screen.")
    else:
        test.fail("Device tree verification failed. Actual label: " + device_tree_label + ", Actual version: " + device_tree_version)
    
    test.log("SVV TAG: GUI-SRV-030 Service Mode RFID Board Version Displayed")
    
    rfid_label = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_10).text).replace("<br>", " ").replace("\n", " ")
    rfid_value = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_7).text)
    
    if rfid_label.strip() == "RFID Version:" and rfid_value.strip() == "01.0B.02.05-20.18.08.06-BL12.12.13.0":
        test.passes("RFID Version verification Passed. " + rfid_label + " " + rfid_value)
    else:
        test.fail("RFID Version verification Failed. Actual Label: " + rfid_label + " Actual Value: " + rfid_value)
        
    test.log("SVV TAG: GUI-SRV-031 Service Mode Carrier Board Version Displayed")
    
    carrier_label = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_11).text).strip()
    carrier_value = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_12).text).strip()
    
    if carrier_label == "Carrier Board:" and carrier_value == "unknown":
        test.passes("Carrier Board verification Passed. " + carrier_label + " " + carrier_value)
    else:
        test.fail("Carrier Board verification Failed. Actual Label: " + carrier_label + " Actual Value: " + carrier_value)
    
    test.log("SVV TAG: GUI-SRV-032 Service Mode Wireless Pedal Board Version Displayed")
    wireless_label = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_13).text).strip()
    wireless_value = str(waitForObjectExists(names.systemSoftwareUpdateWidget_text_QLabel_14).text).strip()
    
    if wireless_label == "Wireless:" and wireless_value == "unknown":
        test.passes("Wireless verification Passed. " + wireless_label + " " + wireless_value)
    else:
        test.fail("Wireless verification Failed. Actual Label: " + wireless_label + " Actual Value: " + wireless_value)
    
    test.log("SVV TAG: GUI-SRV-033 Service Mode Submodule MCU Versions Displayed")
    clickButton(waitForObject(names.systemSetupScreen_WdPushButton))
    control_label = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel).text).replace("\n", " ").strip()
    control_value = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_2).text).strip()
    
    if control_label == "Control MCU" and control_value == "1.4.1.0":
        test.passes("Control MCU verification Passed. " + control_label + ": " + control_value)
    else:
        test.fail("Control MCU verification Failed. Actual: " + control_label + ": " + control_value)
    
    
    laser_label = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_3).text).replace("\n", " ").strip()
    laser_value = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_4).text).strip()
    
    if laser_label == "Laser MCU" and laser_value == "58.2.1.1":
        test.passes("Laser MCU verification Passed. " + laser_label + ": " + laser_value)
    else:
        test.fail("Laser MCU verification Failed. Actual: " + laser_label + ": " + laser_value)
    
    
    safety_label = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_5).text).replace("\n", " ").strip()
    safety_value = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_6).text).strip()
    
    if safety_label == "Safety MCU" and safety_value == "1.3.1.0":
        test.passes("Safety MCU verification Passed. " + safety_label + ": " + safety_value)
    else:
        test.fail("Safety MCU verification Failed. Actual: " + safety_label + ": " + safety_value)
    
    
    optical_label = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_7).text).replace("\n", " ").strip()
    optical_value = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_8).text).strip()
    
    if optical_label == "Optical MCU" and optical_value == "1.6.1.0":
        test.passes("Optical MCU verification Passed. " + optical_label + ": " + optical_value)
    else:
        test.fail("Optical MCU verification Failed. Actual: " + optical_label + ": " + optical_value)
        
    test.log("SVV TAG: GUI-SRV-034 Service Mode Submodule FPGA Versions Displayed")
    
    control_fpga_label = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_9).text).replace("\n", " ").strip()
    control_fpga_value = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_10).text).strip()
    
    if control_fpga_label == "Control FPGA" and control_fpga_value == "1.2.2.0":
        test.passes("Control FPGA verification Passed. " + control_fpga_label + ": " + control_fpga_value)
    else:
        test.fail("Control FPGA verification Failed. Actual: " + control_fpga_label + ": " + control_fpga_value)
    
    
    laser_fpga_label = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_11).text).replace("\n", " ").strip()
    laser_fpga_value = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_12).text).strip()
    
    if laser_fpga_label == "Laser FPGA" and laser_fpga_value == "8.20.1.0":
        test.passes("Laser FPGA verification Passed. " + laser_fpga_label + ": " + laser_fpga_value)
    else:
        test.fail("Laser FPGA verification Failed. Actual: " + laser_fpga_label + ": " + laser_fpga_value)
    
    
    safety_fpga_label = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_13).text).replace("\n", " ").strip()
    safety_fpga_value = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_14).text).strip()
    
    if safety_fpga_label == "Safety FPGA" and safety_fpga_value == "1.3.1.0":
        test.passes("Safety FPGA verification Passed. " + safety_fpga_label + ": " + safety_fpga_value)
    else:
        test.fail("Safety FPGA verification Failed. Actual: " + safety_fpga_label + ": " + safety_fpga_value)
    
    
    optical_fpga_label = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_15).text).replace("\n", " ").strip()
    optical_fpga_value = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_16).text).strip()
    
    if optical_fpga_label == "Optical FPGA" and optical_fpga_value == "1.5.1.0":
        test.passes("Optical FPGA verification Passed. " + optical_fpga_label + ": " + optical_fpga_value)
    else:
        test.fail("Optical FPGA verification Failed. Actual: " + optical_fpga_label + ": " + optical_fpga_value)

    test.log("SVV TAG: GUI-SRV-035 Service Mode Submodule Bootloader Versions Displayed")
    
    control_bootloader_label = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_17).text).replace("\n", " ").strip()
    control_bootloader_value = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_18).text).strip()
    
    if control_bootloader_label == "Control Bootloader" and control_bootloader_value == "2.1.3.0":
        test.passes("Control Bootloader verification Passed. " + control_bootloader_label + ": " + control_bootloader_value)
    else:
        test.fail("Control Bootloader verification Failed. Actual: " + control_bootloader_label + ": " + control_bootloader_value)
    
    
    laser_bootloader_label = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_19).text).replace("\n", " ").strip()
    laser_bootloader_value = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_20).text).strip()
    
    if laser_bootloader_label == "Laser Bootloader" and laser_bootloader_value == "0.0.14.0":
        test.passes("Laser Bootloader verification Passed. " + laser_bootloader_label + ": " + laser_bootloader_value)
    else:
        test.fail("Laser Bootloader verification Failed. Actual: " + laser_bootloader_label + ": " + laser_bootloader_value)
    
    
    safety_bootloader_label = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_21).text).replace("\n", " ").strip()
    safety_bootloader_value = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_22).text).strip()
    
    if safety_bootloader_label == "Safety Bootloader" and safety_bootloader_value == "2.1.0.0":
        test.passes("Safety Bootloader verification Passed. " + safety_bootloader_label + ": " + safety_bootloader_value)
    else:
        test.fail("Safety Bootloader verification Failed. Actual: " + safety_bootloader_label + ": " + safety_bootloader_value)
    
    
    optical_bootloader_label = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_23).text).replace("\n", " ").strip()
    optical_bootloader_value = str(waitForObjectExists(names.systemFirmwareUpdateWidget_text_QLabel_24).text).strip()
    
    if optical_bootloader_label == "Optical Bootloader" and optical_bootloader_value == "1.1.0.0":
        test.passes("Optical Bootloader verification Passed. " + optical_bootloader_label + ": " + optical_bootloader_value)
    else:
        test.fail("Optical Bootloader verification Failed. Actual: " + optical_bootloader_label + ": " + optical_bootloader_value)

    

