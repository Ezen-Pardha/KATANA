
# -*- coding: utf-8 -*-

import names
from common import *
from datetime import datetime


def get_object_text(object_name):
    obj = waitForObjectExists(object_name)
    return str(obj.text).strip()


def verify_actual_value(actual, expected, description):

    actual = str(actual).strip()
    expected = str(expected).strip()

    test.compare(actual, expected, description)


def verify_object_text(object_name, expected, description):

    actual = get_object_text(object_name)

    verify_actual_value(
        actual,
        expected,
        description
    )

    return actual


def verify_last_install_date():

    actual_date = get_last_install_date()

    current_date = datetime.now().date()

    test.verify(
        actual_date != "",
        "Last Install date is displayed. Actual: " + actual_date
    )

    if not actual_date:
        return

    supported_formats = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%m/%d/%Y",
        "%Y/%m/%d",
        "%d-%m-%Y",
        "%b %d, %Y",
        "%B %d, %Y",
        "%d %b %Y",
        "%d %B %Y",
        "%d/%m/%Y %H:%M",
        "%Y-%m-%d %H:%M:%S"
    ]

    parsed_date = None

    for date_format in supported_formats:
        try:
            parsed_date = datetime.strptime(
                actual_date, date_format
            ).date()
            break
        except ValueError:
            continue

    test.verify(
        parsed_date is not None,
        "Last Install date format validation. Actual: " + actual_date
    )

    if parsed_date is not None:

        # test.log(
        #     "Last Install Date | Actual: " +
        #     parsed_date.strftime("%Y-%m-%d") +
        #     " | Expected: " +
        #     current_date.strftime("%Y-%m-%d")
        # )

        test.compare(
            parsed_date,
            current_date,
            "Last Install date matches current system date"
        )


def get_last_install_date():

    return get_object_text(
        names.systemConfigurationWidget_text_QLabel_9
    )


def main():

    mouseClick(
        waitForObject(names.wdPopup_lbText_QLabel),
        73, 0, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(
        waitForObject(names.footswitchPopup_pbWired_WdPushButton)
    )

    verify_object_text(
        names.frRightButtons_Settings_right_WdToolButton,
        "Settings",
        "Settings screen verification"
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbText_QLabel_2),
        111, 14, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(
        waitForObject(names.wdScrollArea_btDownArrow_WdPushButton)
    )

    verify_object_text(
        names.wdScrollArea_item_1_WdButtonGridViewItem,
        "Service",
        "Service menu verification"
    )

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_3),
        123, 37, Qt.NoModifier, Qt.LeftButton
    )

    snooze(3)

    serivce_mode_login_passcode()

    test.verify(
        waitForObjectExists(
            names.systemConfigurationWidget_lbText_QLabel_4
        ).visible,
        "Service Mode screen displayed"
    )


    mouseClick(
        waitForObject(
            names.systemConfigurationWidget_lbText_QLabel_4
        ),
        41, 56, Qt.NoModifier, Qt.LeftButton
    )

    snooze(3)

    clickButton(
        waitForObject(
            names.wdCentral_btDecrease_WdPushButton_3
        )
    )

    snooze(3)

    
    mouseClick(
        waitForObject(names.frBody_lbValue_QLabel_2),
        21, 18, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frBody_lbValue_QLabel_3),
        25, 15, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frBody_lbValue_QLabel),
        66, 15, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frBody_lbValue_QLabel_4),
        7, 22, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.frBody_lbValue_QLabel_7),
        8, 14, Qt.NoModifier, Qt.LeftButton
    )


    try:

        context = currentApplicationContext()
        context.detach()

        snooze(3)

    

    except Exception as error:

        test.fail(
            "Application context detachment failed: " + str(error)
        )
        return

    startApplication("katana")

    snooze(5)

    restart_object = waitForObjectExists(
        names.footswitchPopup_pbWired_WdPushButton
    )

    test.verify(
        restart_object.visible,
        "Application restart verification"
    )

  


    clickButton(
        waitForObject(names.footswitchPopup_pbWired_WdPushButton)
    )

    mouseClick(
        waitForObject(names.frRightButtons_lbText_QLabel_2),
        54, 13, Qt.NoModifier, Qt.LeftButton
    )

    clickButton(
        waitForObject(names.wdScrollArea_btDownArrow_WdPushButton)
    )

    mouseClick(
        waitForObject(names.wdScrollArea_text_QLabel_3),
        146, 32, Qt.NoModifier, Qt.LeftButton
    )

    serivce_mode_login_passcode()

    snooze(3)

    service_screen = waitForObjectExists(
        names.systemConfigurationWidget_text_QLabel_9
    )

    test.verify(
        service_screen.visible,
        "Service Mode re-entry verification"
    )

    mouseClick(
        waitForObject(names.systemConfigurationWidget_text_QLabel_9),
        24, 22, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.systemConfigurationWidget_text_QLabel_9),
        65, 20, Qt.NoModifier, Qt.LeftButton
    )

    mouseClick(
        waitForObject(names.systemConfigurationWidget_text_QLabel_9),
        129, 8, Qt.NoModifier, Qt.LeftButton
    )

    snooze(2)

    verify_last_install_date()
