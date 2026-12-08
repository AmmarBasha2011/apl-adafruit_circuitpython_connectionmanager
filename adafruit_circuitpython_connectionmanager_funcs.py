"""مولّد تلقائياً — مكتبة adafruit_circuitpython_connectionmanager لـ APL.

مكتبة adafruit_connection_manager للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adafruit_connection_manager، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAFRUIT_CIRCUITPYTHON_CONNECTIONMANAGER_FUNCS = {
    "ادافرويت_كونيكتيون_ماناجير_C_بيثون_نيتورك": "adafruit_connection_manager.CPythonNetwork",
    "ادافرويت_كونيكتيون_ماناجير_إنشاء_فاك_سل_كونتيكست": "adafruit_connection_manager.create_fake_ssl_context",
    "ادافرويت_كونيكتيون_ماناجير_جلب_راديو_سل_كونتيكست": "adafruit_connection_manager.get_radio_ssl_context",
    "ادافرويت_كونيكتيون_ماناجير_جلب_راديو_سوكيتبول": "adafruit_connection_manager.get_radio_socketpool",
    "ادافرويت_كونيكتيون_ماناجير_جلب_كونيكتيون_ماناجير": "adafruit_connection_manager.get_connection_manager",
    "ادافرويت_كونيكتيون_ماناجير_كونيكتيون_ماناجير": "adafruit_connection_manager.ConnectionManager",
    "ادافرويت_كونيكتيون_ماناجير_كونيكتيون_ماناجير_أغلق_سوكيت": "adafruit_connection_manager.ConnectionManager.close_socket",
    "ادافرويت_كونيكتيون_ماناجير_كونيكتيون_ماناجير_أغلق_كل": "adafruit_connection_manager.connection_manager_close_all",
    "ادافرويت_كونيكتيون_ماناجير_كونيكتيون_ماناجير_جلب_سوكيت": "adafruit_connection_manager.ConnectionManager.get_socket",
    "ادافرويت_كونيكتيون_ماناجير_كونيكتيون_ماناجير_فري_سوكيت": "adafruit_connection_manager.ConnectionManager.free_socket",
}

ADAFRUIT_CIRCUITPYTHON_CONNECTIONMANAGER_CONSTS = {
}

IMPORT_MODULES = ['adafruit_connection_manager']
IMPORT_CHECK = r"(?<![\w.])(?:adafruit_connection_manager)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAFRUIT_CIRCUITPYTHON_CONNECTIONMANAGER_HELP = [
    "# adafruit_circuitpython_connectionmanager - مكتبة adafruit_connection_manager للغة APL",
]

_ADAFRUIT_CIRCUITPYTHON_CONNECTIONMANAGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adafruit_circuitpython_connectionmanager_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAFRUIT_CIRCUITPYTHON_CONNECTIONMANAGER_CONSTS:
        return ADAFRUIT_CIRCUITPYTHON_CONNECTIONMANAGER_CONSTS[word]
    if word in ADAFRUIT_CIRCUITPYTHON_CONNECTIONMANAGER_FUNCS:
        return ADAFRUIT_CIRCUITPYTHON_CONNECTIONMANAGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAFRUIT_CIRCUITPYTHON_CONNECTIONMANAGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAFRUIT_CIRCUITPYTHON_CONNECTIONMANAGER_TOKEN.sub(_adafruit_circuitpython_connectionmanager_replace, text)
