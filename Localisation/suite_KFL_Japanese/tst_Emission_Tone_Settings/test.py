
# -*- coding: utf-8 -*-

import names
from common import *


def normalize_text(text):
    return " ".join(str(text).split())


def verify_login_localization(language):

    objects = [

    # test.compare(waitForObjectExists(names.o_TabItem_3).text, "放射トーンの設定")
    # test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_8).text), "左")
    # test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_7).text), "右")
    # test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel).text), "自動トーン周波数")
    # test.compare(str(waitForObjectExists(names.wdLeftToneButtons_lbText_QLabel).text), "オン")
    # test.compare(str(waitForObjectExists(names.wdLeftToneButtons_lbText_QLabel_2).text), "オフ")
    # test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_2).text), "トーン周波数")
    # test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_3).text), "トーンピッチ")
    # test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_4).text), "自動トーン周波数")
    # test.compare(str(waitForObjectExists(names.wdRightToneButtons_lbText_QLabel).text), "オン")
    # test.compare(str(waitForObjectExists(names.wdRightToneButtons_lbText_QLabel_2).text), "オフ")
    # test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_5).text), "トーン周波数")
    # test.compare(str(waitForObjectExists(names.emissionToneSettingsWidget_text_QLabel_6).text), "トーンピッチ")



        waitForObject(names.o_TabItem_3),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_8),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_7),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel),
        waitForObject(names.wdLeftToneButtons_lbText_QLabel),
        waitForObject(names.wdLeftToneButtons_lbText_QLabel_2),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_2),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_3),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_4),
        waitForObject(names.wdRightToneButtons_lbText_QLabel),
        waitForObject(names.wdRightToneButtons_lbText_QLabel_2),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_5),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_6),
        waitForObject(names.emissionToneSettingsWidget_text_QLabel_8),
        waitForObject(names.frRightButtons_lbText_QLabel_8),
        waitForObject(names.frLeftButtons_lbText_QLabel_11),
        waitForObject(names.frLeftButtons_lbText_QLabel_10)
    ]

    expected_strings = [
        "Emission Tone Settings",
        "Auto Tone Frequency",
        "On",
        "OFF",
        "Tone Pitch",
        "Tone Frequency",
        "Auto Tone Frequency",
        "On",
        "OFF",
        "Tone Frequency",
        "Tone Pitch",
        "Right",
        "Left",
        "Restore to Defaults",
        "Back",
        "Home"
    ]

    validate_localization(
        objects,
        "Emission Tone Settings",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log(
        "Home >> Preset Screen >> Default >> My Preferences >> Emission Tone Settings"
    )

    select_wired_footswitch()
    settings_to_languages()
    
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_12))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))
    
    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "放射トーンの設定")

    verify_login_localization("Japanese")
    test.fail("ON was not present in the Excel strings.")
    
    
