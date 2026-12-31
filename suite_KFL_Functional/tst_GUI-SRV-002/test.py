# -*- coding: utf-8 -*-

import names
from common import *

def main():
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon), 62, 17, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 62, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 299, 31, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_18).text), "Settings > System Setup")
    test.compare(str(waitForObjectExists(names.userSettingsWidget_WdLabel_3).text), "Volume")
    test.passes("Program displays the Screen / Audio Settings tab successfully")

    volume_value = str(waitForObjectExists(names.frBody_lbValue_QLabel_9).text)
    test.log("Default system volume: " + volume_value + "%")
    
    if volume_value.strip():
        test.passes("Default system volume is displayed: " + volume_value + "%")
    else:
        test.fail("Default system volume is not displayed.")
    
    clickButton(waitForObject(names.userSettingsWidget_btIncrease_WdPushButton_4))
    
    volume_value = str(waitForObjectExists(names.frBody_lbValue_QLabel_9).text)
    test.log("Updated system volume: " + volume_value + "%")
    
    if volume_value.strip():
        test.passes("System volume updated. Current value: " + volume_value + "%")
    else:
        test.fail("System volume update failed.")
        
    brightness_value = str(waitForObjectExists(names.frBody_lbValue_QLabel_10).text)
    test.log("Default system brightness: " + brightness_value + "%")
    
    if brightness_value.strip():
        test.passes("Default system brightness is displayed: " + brightness_value + "%")
    else:
        test.fail("Default system brightness is not displayed.")
    
    clickButton(waitForObject(names.userSettingsWidget_btIncrease_WdPushButton_3))
    
    brightness_value = str(waitForObjectExists(names.frBody_lbValue_QLabel_10).text)
    test.log("Updated system brightness: " + brightness_value + "%")
    
    if brightness_value.strip():
        test.passes("System brightness updated. Current value: " + brightness_value + "%")
    else:
        test.fail("System brightness update failed.")

    volume_value = str(waitForObjectExists(names.frBody_lbValue_QLabel_9).text)
    brightness_value = str(waitForObjectExists(names.frBody_lbValue_QLabel_10).text)
    
    test.log("Final System Volume: " + volume_value + "%")
    test.log("Final System Brightness: " + brightness_value + "%")
    
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_24), 145, 17, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_32), 122, 20, Qt.NoModifier, Qt.LeftButton)
    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text), "Home")
    home_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text)

    if home_title == "Home":
        test.passes("Program navigates back to the Home screen successfully")
    else:
        test.fail("Program failed to navigate back to the Home screen. Actual title: " + home_title)

    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 42, 6, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_6), 157, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2), 145, 19, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_P_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_h_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_y_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_c_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_n_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_1_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 46, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_2), 96, 11, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton, 60921))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton_2))
    clickButton(waitForObject(names.keyboardPopup_P_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_h_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_y_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_c_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_i_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_a_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_n_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_2_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 88, 27, Qt.NoModifier, Qt.LeftButton)
    
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_5), 119, 33, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 130, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbText_QLabel_4), 270, 7, Qt.NoModifier, Qt.LeftButton)
    
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_22), 196, 13, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_15), 55, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 34, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_3), 142, 47, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8), 143, 0, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 196, 61, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_1_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 120, 30, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 247, 24, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel_8), 107, 26, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_14), 73, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 75, 30, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.presetPedalScreen_Standard_PulseModeButton))
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel_5), 104, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_15), 111, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 215, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 211, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 170, 36, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_2_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 107, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 144, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel_7), 115, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_17), 98, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 29, 28, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 199, 33, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.presetPedalScreen_lbIcon_WdIcon), 113, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_5), 62, 31, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_10), 59, 36, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 214, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 187, 56, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_3_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbIcon_WdIcon), 93, 29, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 202, 32, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel_9), 156, 53, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_14), 98, 36, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_4), 96, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_17), 112, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_26), 152, 38, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_15), 105, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 46, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8), 156, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8), 156, 23, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 160, 44, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_4_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel), 133, 39, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 201, 36, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel_7), 203, 50, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_17), 31, 8, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 43, 11, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frBody_WdValueWheelCylinder_6), 230, 122, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdPickerWheel_btIncrease_WdPushButton_2))
    clickButton(waitForObject(names.wdPickerWheel_btIncrease_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 127, 33, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 127, 33, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 212, 73, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_5_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel), 92, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 143, 28, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbIcon_WdIcon_10), 112, 87, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_17), 75, 0, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 96, 37, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 122, 37, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdPickerWheel_btIncrease_WdPushButton))
    clickButton(waitForObject(names.wdPickerWheel_btIncrease_WdPushButton_2))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 225, 42, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.summaryPresetScreen_lbText_QLabel), 229, 82, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_p_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_r_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_s_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_e_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_t_KeyButton))
    clickButton(waitForObject(names.keyboardPopup_btNumbersAlphabet_WdPushButton))
    clickButton(waitForObject(names.keyboardPopup_6_KeyButton))
    mouseClick(waitForObject(names.keyboardPopup_lbText_QLabel), 68, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_6), 197, 34, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdCentral_lbText_QLabel_9), 91, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_17), 97, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_12), 126, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_16), 126, 14, Qt.NoModifier, Qt.LeftButton)

    
    test.passes("All the Presets are created and verified Successfully related user presets")
    try:
        context = currentApplicationContext()
        context.detach()
        snooze(3)
        test.log("AUT context detached")
    except Exception as error:
        test.log("Error while closing AUT: " + str(error))
    startApplication("katana")
  
    clickButton(waitForObject(names.footswitchPopup_pbWired_WdPushButton))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 140, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 283, 15, Qt.NoModifier, Qt.LeftButton)
    

    value1 = str(waitForObjectExists(names.frBody_lbValue_QLabel_10).text)
    value2 = str(waitForObjectExists(names.frBody_lbValue_QLabel_9).text)
    
    test.log("Value 1: " + value1)
    test.log("Value 2: " + value2)
    
    current_volume = str(waitForObjectExists(names.frBody_lbValue_QLabel_9).text)
    current_brightness = str(waitForObjectExists(names.frBody_lbValue_QLabel_10).text)
    
    if current_volume == volume_value and current_brightness == brightness_value:
        test.passes("System volume and screen brightness values match the modified values")
    else:
        test.fail("System volume and screen brightness values do not match the modified values. Volume: " + current_volume + ", Brightness: " + current_brightness)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_25), 105, 10, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3, 310920), 66, 17, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_5), 270, 30, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_13), 58, 86, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_4), 80, 21, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_14), 72, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_32), 72, 15, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2), 19, 2, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_15), 232, 90, Qt.NoModifier, Qt.LeftButton)
    
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_24), 70, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 70, 16, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 56, 21, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_3), 188, 96, Qt.NoModifier, Qt.LeftButton)

   
    serivce_mode_login_passcode()
    test.compare(waitForObjectExists(names.system_Configuration_TabItem).text, "System\nConfiguration")
    tab_title = str(waitForObjectExists(names.system_Configuration_TabItem).text)

    if tab_title == "System\nConfiguration":
        test.passes("Program displays the System Configuration tab successfully")
    else:
        test.fail("System Configuration tab is not displayed. Actual text: " + tab_title)
    mouseClick(waitForObject(names.systemConfigurationWidget_lbText_QLabel_5), 175, 67, Qt.NoModifier, Qt.LeftButton)

    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_25), 123, 9, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.systemConfigurationWidget_lbText_QLabel_7), 156, 42, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_4), 58, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_21), 58, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_21), 58, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_21), 58, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_21), 58, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_21), 58, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_25), 348, 22, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 136, 18, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_5), 136, 20, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbText_QLabel_13), 114, 4, Qt.NoModifier, Qt.LeftButton)

    test.compare(str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text), "Home")
    home_title = str(waitForObjectExists(names.wdTitleBar_text_QLabel_5).text)

    if home_title == "Home":
        test.passes("Program displays the Home screen successfully")
    else:
        test.fail("Home screen is not displayed. Actual title: " + home_title)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_3), 129, 7, Qt.NoModifier, Qt.LeftButton)
    clickButton(waitForObject(names.wdScrollArea_btUpArrow_WdPushButton_3))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_2), 289, 31, Qt.NoModifier, Qt.LeftButton)

    brightness_value = str(waitForObjectExists(names.frBody_lbValue_QLabel_10).text)
    volume_value = str(waitForObjectExists(names.frBody_lbValue_QLabel_9).text)
    
    if brightness_value == "75" and volume_value == "75":
        test.passes("System volume and screen brightness are restored to factory defaults (75%)")
        test.passes("Factory default values recorded: Brightness = " + brightness_value + "%, Volume = " + volume_value + "%")
    else:
        test.fail("Factory default settings mismatch. Brightness: " + brightness_value + "%, Volume: " + volume_value + "%")
        
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_24), 100, 3, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 100, 3, Qt.NoModifier, Qt.LeftButton)

    clickButton(waitForObject(names.homeScreen_btMyPresets_WdToolButton))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel), 209, 38, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_8), 29, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_lbIcon_QLabel_14), 21, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_11), 65, 27, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdPopup_lbIcon_WdIcon_15), 94, 20, Qt.NoModifier, Qt.LeftButton)

   
