
# -*- coding: utf-8 -*-

import names
from common import *


def get_value(label):
    obj = waitForObject(label)
    value = obj.text

    if hasattr(value, "toString"):
        value = value.toString()

    value = str(value).strip()
    result = 0

    for char in value:
        digit = ord(char) - ord("0")
        if digit < 0 or digit > 9:
            test.fail("Invalid numeric value: {}".format(value))
            return 0
        result = result * 10 + digit

    return result


def check_step(label, button, field, expected):
    clickButton(waitForObject(button))
    actual = get_value(label)

    test.log("{}: {}".format(field, actual))
    test.compare(actual, expected, "{} expected {}".format(field, expected))

    return actual


def verify_full_range(label, increase_button, decrease_button,
                      field, minimum, maximum):

    current = get_value(label)

    while current > minimum:
        current = check_step(
            label, decrease_button, field + " Decrease", current - 1
        )

    test.compare(current, minimum, field + " Minimum Limit")

    check_step(
        label, decrease_button, field + " Minimum Boundary", minimum
    )

    current = get_value(label)

    while current < maximum:
        current = check_step(
            label, increase_button, field + " Increase", current + 1
        )

    test.compare(current, maximum, field + " Maximum Limit")

    check_step(
        label, increase_button, field + " Maximum Boundary", maximum
    )

    current = get_value(label)

    while current > minimum:
        current = check_step(
            label, decrease_button, field + " Decrease", current - 1
        )


def set_month(target_month):
    label = names.frBody_lbValue_QLabel_2

    while get_value(label) > target_month:
        clickButton(waitForObject(
            names.wdCentral_btDecrease_WdPushButton_3
        ))

    while get_value(label) < target_month:
        clickButton(waitForObject(
            names.wdCentral_btIncrease_WdPushButton_3
        ))

    test.compare(
        get_value(label), target_month,
        "Set Month to {}".format(target_month)
    )


def verify_min_year():
    year_label = names.frBody_lbValue_QLabel
    decrease_button = names.wdCentral_btDecrease_WdPushButton_5

    current_year = get_value(year_label)

    while current_year > 2018:
        clickButton(waitForObject(decrease_button))
        current_year = get_value(year_label)

    test.compare(current_year, 2018, "Year Minimum Limit")

    clickButton(waitForObject(decrease_button))
    after_decrease = get_value(year_label)

    test.compare(
        after_decrease, 2018,
        "Year should not decrease below 2018"
    )


def verify_day_range(month, maximum_day):
    set_month(month)

    verify_full_range(
        names.frBody_lbValue_QLabel_3,
        names.wdCentral_btIncrease_WdPushButton_4,
        names.wdCentral_btDecrease_WdPushButton_7,
        "Day (Month {})".format(month),
        1,
        maximum_day
    )


def verify_meridiem(value):
    combo = names.wdCentral_cbMeridiem_WdComboBox

    mouseClick(
        waitForObject(combo),
        254, 69,
        Qt.NoModifier,
        Qt.LeftButton
    )

    mouseClick(
        waitForObjectItem(combo, value),
        50, 40,
        Qt.NoModifier,
        Qt.LeftButton
    )

    actual = str(
        waitForObject(names.cbMeridiem_QLineEdit).text
    ).strip()

    test.compare(actual, value, "AM/PM selection - {}".format(value))


def main():

    mouseClick(
        waitForObject(names.wdPopup_lbText_QLabel),
        93, 6,
        Qt.NoModifier,
        Qt.LeftButton
    )

    clickButton(waitForObject(
        names.footswitchPopup_pbWired_WdPushButton
    ))

    mouseClick(
        waitForObject(names.frRightButtons_lbIcon_WdIcon_3),
        86, 34,
        Qt.NoModifier,
        Qt.LeftButton
    )

    clickButton(waitForObject(
        names.wdScrollArea_btDownArrow_WdPushButton
    ))

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_3),
        55, 32,
        Qt.NoModifier,
        Qt.LeftButton
    )

    serivce_mode_login_passcode()

    mouseClick(
        waitForObject(names.systemConfigurationWidget_lbText_QLabel_4),
        66, 42,
        Qt.NoModifier,
        Qt.LeftButton
    )

    waitForObject(names.systemSetupScreen_WdPopup_WdDateTimePopup)
    test.log("Date/Time popup opened")

    # Month: 1 to 12
    verify_full_range(
        names.frBody_lbValue_QLabel_2,
        names.wdCentral_btIncrease_WdPushButton_3,
        names.wdCentral_btDecrease_WdPushButton_3,
        "Month",
        1,
        12
    )

    # Day: January 1 to 31
    verify_day_range(1, 31)

    # Day: April 1 to 30
    verify_day_range(4, 30)

    # Day: February 1 to 28
    verify_day_range(2, 28)

    # Year: verify minimum only (2018)
    verify_min_year()

    # Hour: 1 to 12
    hour_frame = {
        "container": names.wdPopup_wdCentral_QFrame_5,
        "name": "frBody",
        "occurrence": 4,
        "type": "QFrame",
        "visible": 1
    }

    hour_label = {
        "container": hour_frame,
        "name": "lbValue",
        "type": "QLabel",
        "visible": 1
    }

    verify_full_range(
        hour_label,
        names.wdCentral_btIncrease_WdPushButton_7,
        names.wdCentral_btDecrease_WdPushButton_4,
        "Hour",
        1,
        12
    )

    # Minute: 0 to 59
    verify_full_range(
        names.frBody_lbValue_QLabel_4,
        names.wdCentral_btIncrease_WdPushButton_5,
        names.wdCentral_btDecrease_WdPushButton_6,
        "Minute",
        0,
        59
    )

    # AM/PM selection
    verify_meridiem("PM")
    verify_meridiem("AM")

    test.log("Date/Time range verification completed")
