import names
from common import *


def normalize_text(text):
    """Normalize unnecessary whitespace and line breaks."""
    return " ".join(str(text).split())


def verify_login_localization(language):
    
    objects = [
        waitForObject(names.wdTitleBar_text_QLabel_11),
        waitForObject(names.summaryPresetScreen_pbPresetName_QLabel),
        waitForObject(names.summaryPresetScreen_lbPedalSide_QLabel),
        waitForObject(names.summaryPresetScreen_text_QLabel),
        waitForObject(names.summaryPresetScreen_lbPedalSide_QLabel_2),
        waitForObject(names.summaryPresetScreen_text_QLabel_2),
        waitForObject(names.summaryPresetScreen_lbPulseMode_QLabel),
        waitForObject(names.summaryPresetScreen_lbFreq_QLabel),
        waitForObject(names.summaryPresetScreen_lbPower_QLabel),
        waitForObject(names.summaryPresetScreen_lbFreqUnit_QLabel),
        waitForObject(names.summaryPresetScreen_lbPowerUnit_QLabel),
        waitForObject(names.summaryPresetScreen_lbEnergyUnit_QLabel),
        waitForObject(names.summaryPresetScreen_lbPeakPower_QLabel),
        waitForObject(names.summaryPresetScreen_lbPulseMode_QLabel_2),
        waitForObject(names.summaryPresetScreen_lbFreq_QLabel_2),
        waitForObject(names.summaryPresetScreen_lbPower_QLabel_2),
        waitForObject(names.frLeftButtons_lbText_QLabel_14),
        waitForObject(names.frLeftButtons_lbText_QLabel_15),
        waitForObjectExists(names.summaryPresetScreen_lbPulseEnergy_QLabel),
        waitForObjectExists(names.summaryPresetScreen_lbPulseEnergy_QLabel_2),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_10),
        waitForObjectExists(names.summaryPresetScreen_lbText_QLabel),
        waitForObjectExists(names.summaryPresetScreen_lbPhysician_QLabel),
        waitForObjectExists(names.summaryPresetScreen_lbPhysicianName_QLabel),
        waitForObjectExists(names.wdTitleBar_text_QLabel_12)
    ]

    expected_strings = [
        "3/3 - Name",
        "Preset name",
        "Left",
        "Left Pedal",
        "Right",
        "Right Pedal",
        "Standard",
        "Frequency",
        "Power",
        "Hz",
        "W",
        "Pulse Energy",
        "J",
        "Peak Power",
        "Standard",
        "Frequency",
        "Pulse Energy",
        "Power",
        "Home",
        "Back",
        "Save",
        "Enter Preset Name",
        "Physician",
        "Default",
        "Settings > ... >Add Preset"
    ]

    validate_localization(
        objects,
        "Add> preset",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log(
        "Home >> Preset Screen >> Default >> Add >> "
        "Left Pedal >> Right Pedal >> Preset Summary"
    )

    select_wired_footswitch()
    settings_to_languages()
    clickButton(waitForObject(names.wdScrollArea_btDownArrow_WdPushButton_2))
    mouseClick(waitForObject(names.wdScrollArea_lbText_WdLabel_5), 167, 84, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_wdBottom_QWidget_2), 115, 46, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10), 107, 14, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 360, 108, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 81, 43, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6), 79, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8), 79, 1, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9), 272, 12, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_9), 192, 3, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Czech")
    test.fail("Enter preset name, Default, Settings > ... >Add Preset strings not found in excel")
