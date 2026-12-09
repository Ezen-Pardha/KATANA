# -*- coding: utf-8 -*-

import names
from common import *


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdTitleBar_text_QLabel_15),
        waitForObjectExists(names.fecha_Hora_HeaderViewItem),
        waitForObjectExists(names.n_mero_de_serie_de_la_fibra_HeaderViewItem),
        waitForObjectExists(names.tama_o_de_La_fibra_HeaderViewItem),
        waitForObjectExists(names.uso_De_Fibra_HeaderViewItem),
        waitForObjectExists(names.tiempo_total_del_l_ser_mm_ss_HeaderViewItem),
        waitForObjectExists(names.pulsos_totales_HeaderViewItem),
        waitForObjectExists(names.energ_a_total_kJ_HeaderViewItem),
        waitForObjectExists(names.modo_de_pulso_HeaderViewItem),
        waitForObjectExists(names.potencia_W_HeaderViewItem),
        waitForObjectExists(names.frecuencia_Hz_HeaderViewItem),
        waitForObjectExists(names.potencia_m_xima_HeaderViewItem),
        waitForObjectExists(names.frRightButtons_lbText_QLabel_12),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_20),
        waitForObjectExists(names.frLeftButtons_lbText_QLabel_21)
    ]

    expected_strings = [
        "Settings > Treatment logs",
        "Date/Time",
        "Fiber serial number:",
        "Fiber size",
        "Fiber usage",
        "Total laser time mm:ss",
        "Total pulses",
        "Total energy kJ",
        "Pulse mode",
        "Power W",
        "Frequency Hz",
        "Export logs",
        "Back",
        "Home"
    ]

    validate_localization(
        objects,
        "Treatment Logs",
        expected_strings,
        language,
        EXCEL_PATH
    )


def main():

    test.log("Home>>Settings>TreatmentLogs")

    select_wired_footswitch()
    settings_to_languages()

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_7))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_2))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_4))

    test.compare(
        str(waitForObjectExists(names.wdTitleBar_text_QLabel_15).text),
        "> ... > Registros del tratamiento"
    )


    test.compare(" ".join(str(waitForObjectExists(names.n_mero_de_serie_de_la_fibra_HeaderViewItem).text).split()),
        "Número de serie de la fibra:"
    )

    test.compare(" ".join(str(waitForObjectExists(names.tama_o_de_La_fibra_HeaderViewItem).text).split()),
        "Tamaño de La fibra"
    )

    test.compare(" ".join(str(waitForObjectExists(names.uso_De_Fibra_HeaderViewItem).text).split()),
        "Uso De Fibra"
    )

    test.compare(" ".join(str(waitForObjectExists(names.tiempo_total_del_l_ser_mm_ss_HeaderViewItem).text).split()),
        "Tiempo total del láser mm:ss"
    )

    test.compare(" ".join(str(waitForObjectExists(names.pulsos_totales_HeaderViewItem).text).split()),
        "Pulsos totales"
    )

    test.compare(" ".join(str(waitForObjectExists(names.energ_a_total_kJ_HeaderViewItem).text).split()),
        "Energía total kJ"
    )

    scrollTo(waitForObject(names.tvLog_QScrollBar), 1)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 2)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 3)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 4)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 5)
    scrollTo(waitForObject(names.tvLog_QScrollBar), 5)


    test.compare(" ".join(str(waitForObjectExists(names.potencia_W_HeaderViewItem).text).split()),
        "Potencia W"
    )

    test.compare(" ".join(str(waitForObjectExists(names.frecuencia_Hz_HeaderViewItem).text).split()),
        "Frecuencia Hz"
    )

    verify_login_localization("Spanish")