"""مولّد تلقائياً — مكتبة wexample_wallet لـ APL.

مكتبة wexample_wallet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wexample_wallet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WEXAMPLE_WALLET_FUNCS = {
    "ويكسامبل_واليت_استثناء_كريدينتيال_نوت_فاوند_استثناء_كريدينتيال_نوت_فاوند_استثناء": "wexample_wallet.exception.credential_not_found_exception.CredentialNotFoundException",
    "ويكسامبل_واليت_استثناء_ميسينج_كريدينتيال_باراميتير_استثناء_ميسينج_كريدينتيال_باراميتير_استثناء": "wexample_wallet.exception.missing_credential_parameter_exception.MissingCredentialParameterException",
    "ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير": "wexample_wallet.common.secret_cipher.SecretCipher",
    "ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_ديكريبت": "wexample_wallet.common.secret_cipher.SecretCipher.decrypt",
    "ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_هل_ينابليد": "wexample_wallet.common.secret_cipher.SecretCipher.is_enabled",
    "ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_هل_ينكريبتيد": "wexample_wallet.common.secret_cipher.SecretCipher.is_encrypted",
    "ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_ينكريبت": "wexample_wallet.common.secret_cipher.SecretCipher.encrypt",
    "ويكسامبل_واليت_كومون_كريدينتيال_كريدينتيال": "wexample_wallet.common.credential.Credential",
    "ويكسامبل_واليت_كومون_كريدينتيال_كريدينتيال_جلب": "wexample_wallet.common.credential.Credential.get",
    "ويكسامبل_واليت_كومون_كريدينتيال_نوع_كريدينتيال_نوع": "wexample_wallet.common.credential_type.CredentialType",
    "ويكسامبل_واليت_كومون_كريدينتيال_نوع_كريدينتيال_نوع_جلب_ميسينج_باراميتيرس": "wexample_wallet.common.credential_type.CredentialType.get_missing_parameters",
    "ويكسامبل_واليت_كومون_كريدينتيال_نوع_كريدينتيال_نوع_فاليدات": "wexample_wallet.common.credential_type.CredentialType.validate",
    "ويكسامبل_واليت_كومون_كريدينتيال_نوع_كريدينتيال_نوع_فروم_ملف": "wexample_wallet.common.credential_type.CredentialType.from_file",
    "ويكسامبل_واليت_كومون_واليت_واليت": "wexample_wallet.common.wallet.Wallet",
    "ويكسامبل_واليت_كومون_واليت_واليت_أضف": "wexample_wallet.common.wallet.Wallet.add",
    "ويكسامبل_واليت_كومون_واليت_واليت_جد_حسب_نوع": "wexample_wallet.common.wallet.Wallet.find_by_type",
    "ويكسامبل_واليت_كومون_واليت_واليت_جلب": "wexample_wallet.common.wallet.Wallet.get",
    "ويكسامبل_واليت_كومون_واليت_واليت_جلب_حسب_نوع": "wexample_wallet.common.wallet.Wallet.get_by_type",
    "ويكسامبل_واليت_كومون_واليت_واليت_فروم_قاموس": "wexample_wallet.common.wallet.Wallet.from_dict",
    "ويكسامبل_واليت_كومون_واليت_واليت_فروم_ملف": "wexample_wallet.common.wallet.Wallet.from_file",
    "ويكسامبل_واليت_كومون_واليت_واليت_يملك": "wexample_wallet.common.wallet.Wallet.has",
}

WEXAMPLE_WALLET_CONSTS = {
    "ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_NONCE_طول": "wexample_wallet.common.secret_cipher.SECRET_CIPHER_NONCE_LENGTH",
    "ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_TAG_طول": "wexample_wallet.common.secret_cipher.SECRET_CIPHER_TAG_LENGTH",
    "ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_بريفيكس": "wexample_wallet.common.secret_cipher.SECRET_CIPHER_PREFIX",
    "ويكسامبل_واليت_كومون_كريدينتيال_نوع_TYPE_تشيكينج": "wexample_wallet.common.credential_type.TYPE_CHECKING",
    "ويكسامبل_واليت_كومون_واليت_TYPE_تشيكينج": "wexample_wallet.common.wallet.TYPE_CHECKING",
}

IMPORT_MODULES = ['wexample_wallet', 'wexample_wallet.common.credential', 'wexample_wallet.common.credential_type', 'wexample_wallet.common.secret_cipher', 'wexample_wallet.common.wallet', 'wexample_wallet.exception.credential_not_found_exception', 'wexample_wallet.exception.missing_credential_parameter_exception']
IMPORT_CHECK = r"(?<![\w.])(?:wexample_wallet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WEXAMPLE_WALLET_HELP = [
    "# wexample_wallet - مكتبة wexample_wallet للغة APL",
]

_WEXAMPLE_WALLET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wexample_wallet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WEXAMPLE_WALLET_CONSTS:
        return WEXAMPLE_WALLET_CONSTS[word]
    if word in WEXAMPLE_WALLET_FUNCS:
        return WEXAMPLE_WALLET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WEXAMPLE_WALLET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WEXAMPLE_WALLET_TOKEN.sub(_wexample_wallet_replace, text)
