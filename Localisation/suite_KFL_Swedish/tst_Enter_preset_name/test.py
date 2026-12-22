import names
from common import *


def normalize_text(text):
    """Normalize unnecessary whitespace and line breaks."""
    return " ".join(str(text).split())

def verify_login_localization(language):

    objects = [
        waitForObject(names.wdTitleBar_text_QLabel_12),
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
        waitForObject(names.frLeftButtons_lbText_QLabel_16),
        waitForObject(names.frLeftButtons_lbText_QLabel_17),
        waitForObjectExists(names.summaryPresetScreen_lbPulseEnergy_QLabel),
        waitForObjectExists(names.summaryPresetScreen_lbPulseEnergy_QLabel_2),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_12),
        waitForObjectExists(names.summaryPresetScreen_lbText_QLabel),
        waitForObjectExists(names.summaryPresetScreen_lbPhysician_QLabel),
        waitForObjectExists(names.summaryPresetScreen_lbPhysicianName_QLabel),
        waitForObjectExists(names.wdTitleBar_text_QLabel_11)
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
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7), 279, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7), 80, 25, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_6), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frLeftButtons_lbText_QLabel_7), 99, 5, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4), 360, 108, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8), 131, 35, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6), 76, 0, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_4), 74, 45, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 172, 39, Qt.NoModifier, Qt.LeftButton)
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_5), 130, 18, Qt.NoModifier, Qt.LeftButton)
    verify_login_localization("Swedish")
    test.fail("Enter preset name, Default, Settings > ... >Add Preset strings not found in excel. Power string is failing because it is present as Effekt in excel and Styrka in the application.")
