import re
import names
from common import *

def normalize_text(text):
    """Remove HTML tags and unnecessary whitespace."""
    text = re.sub(r"<[^>]+>", "", str(text))
    return " ".join(text.split())


def verify_login_localization(language):

    objects = [
        waitForObjectExists(names.wdPopup_lbTitle_WdLabel),

        waitForObjectExists(
            names.wdCentral_div_style_line_height_130_Le_impostazioni_predefinite_del_segnale_acustico_di_emissione_verranno_ripristinate_Vuoi_continuare_div_QLabel
        ),
        waitForObjectExists(names.wdPopup_lbText_QLabel_6),
        waitForObjectExists(names.wdPopup_lbText_QLabel_7)
    ]

    expected_strings = [
        "Restore to Defaults?",
        "Emission Tone Settings defaults will be restored. Do you wish to continue?",
        "Yes",
        "No"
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
        "Home >> Preset Screen >> Default >> My Preferences >> "
        "Emission Tone Settings >> Restore Defaults Popup"
    )

    select_wired_footswitch()
    settings_to_languages()

    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_13))
    mouseClick(waitForObject(names.frRightButtons_lbIcon_WdIcon_7))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_9))
    mouseClick(waitForObject(names.frLeftButtons_lbIcon_WdIcon_10))
    mouseClick(waitForObject(names.homeScreen_lbIcon_WdIcon_4))
    mouseClick(waitForObject(names.wdScrollArea_text_QLabel_8))
    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_6))

    clickTab(waitForObject(names.userPreferensesScreen_wdTabWidget_WdTabWidget), "Impostazioni segnale\nacustico di\nemissione")

    mouseClick(waitForObject(names.frRightButtons_lbText_QLabel_8))


    # test.compare(
    #     normalize_text(waitForObjectExists(names.wdPopup_lbTitle_WdLabel).text),
    #     "¿Restaurar a valores predeterminados?"
    # )
    #
    # test.compare(
    #     normalize_text(
    #         waitForObjectExists(
    #             names.wdCentral_div_style_line_height_130_Se_restablecer_n_los_valores_predeterminados_de_la_configuraci_n_del_tono_de_emisi_n_Desea_continuar_div_QLabel
    #         ).text
    #     ),
    #     "Se restablecerán los valores predeterminados de la configuración del tono de emisión. ¿Desea continuar?"
    # )
    #
    # test.compare(
    #     normalize_text(waitForObjectExists(names.wdPopup_lbText_QLabel_6).text),
    #     "Sí"
    # )
    # test.compare(
    #     normalize_text(waitForObjectExists(names.wdPopup_lbText_QLabel_7).text),
    #     "No"
    # )
    verify_login_localization("Italian")
