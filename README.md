# مكتبة wexample_wallet للغة APL

مكتبة wexample_wallet للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wexample_wallet`.

## التثبيت

```
عمار مكتبة تحميل wexample_wallet
```

أو من داخل مشروعك:

```apl
استورد wexample_wallet
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wexample_wallet`، فلازم تكون متسطبة:

```
pip install wexample-wallet
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 21، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ويكسامبل_واليت_استثناء_كريدينتيال_نوت_فاوند_استثناء_كريدينتيال_نوت_فاوند_استثناء` | `wexample_wallet.exception.credential_not_found_exception.CredentialNotFoundException` | دالة |
| `ويكسامبل_واليت_استثناء_ميسينج_كريدينتيال_باراميتير_استثناء_ميسينج_كريدينتيال_باراميتير_استثناء` | `wexample_wallet.exception.missing_credential_parameter_exception.MissingCredentialParameterException` | دالة |
| `ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير` | `wexample_wallet.common.secret_cipher.SecretCipher` | دالة |
| `ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_ديكريبت` | `wexample_wallet.common.secret_cipher.SecretCipher.decrypt` | دالة |
| `ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_هل_ينابليد` | `wexample_wallet.common.secret_cipher.SecretCipher.is_enabled` | دالة |
| `ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_هل_ينكريبتيد` | `wexample_wallet.common.secret_cipher.SecretCipher.is_encrypted` | دالة |
| `ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_ينكريبت` | `wexample_wallet.common.secret_cipher.SecretCipher.encrypt` | دالة |
| `ويكسامبل_واليت_كومون_كريدينتيال_كريدينتيال` | `wexample_wallet.common.credential.Credential` | دالة |
| `ويكسامبل_واليت_كومون_كريدينتيال_كريدينتيال_جلب` | `wexample_wallet.common.credential.Credential.get` | دالة |
| `ويكسامبل_واليت_كومون_كريدينتيال_نوع_كريدينتيال_نوع` | `wexample_wallet.common.credential_type.CredentialType` | دالة |
| `ويكسامبل_واليت_كومون_كريدينتيال_نوع_كريدينتيال_نوع_جلب_ميسينج_باراميتيرس` | `wexample_wallet.common.credential_type.CredentialType.get_missing_parameters` | دالة |
| `ويكسامبل_واليت_كومون_كريدينتيال_نوع_كريدينتيال_نوع_فاليدات` | `wexample_wallet.common.credential_type.CredentialType.validate` | دالة |
| `ويكسامبل_واليت_كومون_كريدينتيال_نوع_كريدينتيال_نوع_فروم_ملف` | `wexample_wallet.common.credential_type.CredentialType.from_file` | دالة |
| `ويكسامبل_واليت_كومون_واليت_واليت` | `wexample_wallet.common.wallet.Wallet` | دالة |
| `ويكسامبل_واليت_كومون_واليت_واليت_أضف` | `wexample_wallet.common.wallet.Wallet.add` | دالة |
| `ويكسامبل_واليت_كومون_واليت_واليت_جد_حسب_نوع` | `wexample_wallet.common.wallet.Wallet.find_by_type` | دالة |
| `ويكسامبل_واليت_كومون_واليت_واليت_جلب` | `wexample_wallet.common.wallet.Wallet.get` | دالة |
| `ويكسامبل_واليت_كومون_واليت_واليت_جلب_حسب_نوع` | `wexample_wallet.common.wallet.Wallet.get_by_type` | دالة |
| `ويكسامبل_واليت_كومون_واليت_واليت_فروم_قاموس` | `wexample_wallet.common.wallet.Wallet.from_dict` | دالة |
| `ويكسامبل_واليت_كومون_واليت_واليت_فروم_ملف` | `wexample_wallet.common.wallet.Wallet.from_file` | دالة |
| `ويكسامبل_واليت_كومون_واليت_واليت_يملك` | `wexample_wallet.common.wallet.Wallet.has` | دالة |
| `ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_NONCE_طول` | `wexample_wallet.common.secret_cipher.SECRET_CIPHER_NONCE_LENGTH` | ثابت |
| `ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_TAG_طول` | `wexample_wallet.common.secret_cipher.SECRET_CIPHER_TAG_LENGTH` | ثابت |
| `ويكسامبل_واليت_كومون_سيكريت_سيفير_سيكريت_سيفير_بريفيكس` | `wexample_wallet.common.secret_cipher.SECRET_CIPHER_PREFIX` | ثابت |
| `ويكسامبل_واليت_كومون_كريدينتيال_نوع_TYPE_تشيكينج` | `wexample_wallet.common.credential_type.TYPE_CHECKING` | ثابت |
| `ويكسامبل_واليت_كومون_واليت_TYPE_تشيكينج` | `wexample_wallet.common.wallet.TYPE_CHECKING` | ثابت |
