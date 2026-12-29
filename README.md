Last updated: 2026-12-14

# مكتبة hsslms للغة APL

مكتبة hsslms للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hsslms`.

## التثبيت

```
عمار مكتبة تحميل hsslms
```

أو من داخل مشروعك:

```apl
استورد hsslms
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hsslms`، فلازم تكون متسطبة:

```
pip install hsslms
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 47، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هسلمس_بيرشس_بيرس_HSS_بريف` | `hsslms.pershss.PersHSS_Priv` | دالة |
| `هسلمس_بيرشس_بيرس_HSS_بريف_ساف` | `hsslms.pershss.PersHSS_Priv.save` | دالة |
| `هسلمس_بيرشس_بيرس_HSS_بريف_سيجن` | `hsslms.pershss.PersHSS_Priv.sign` | دالة |
| `هسلمس_بيرشس_بيرس_HSS_بريف_فروم_ملف` | `hsslms.pershss.PersHSS_Priv.from_file` | دالة |
| `هسلمس_بيرشس_كدف` | `hsslms.pershss.kdf` | دالة |
| `هسلمس_ريستريكتيد_ونبيكلير_ريستريكتيد_لودس` | `hsslms.restricted_unpickler.restricted_loads` | دالة |
| `هسلمس_ريستريكتيد_ونبيكلير_ريستريكتيد_ونبيكلير` | `hsslms.restricted_unpickler.RestrictedUnpickler` | دالة |
| `هسلمس_ريستريكتيد_ونبيكلير_ريستريكتيد_ونبيكلير_جد_كلاس` | `hsslms.restricted_unpickler.RestrictedUnpickler.find_class` | دالة |
| `هسلمس_لمس_LMS_بريف` | `hsslms.lms.LMS_Priv` | دالة |
| `هسلمس_لمس_LMS_بريف_جلب_افيل_سيجناتوريس` | `hsslms.lms.LMS_Priv.get_avail_signatures` | دالة |
| `هسلمس_لمس_LMS_بريف_جين_بوب` | `hsslms.lms.LMS_Priv.gen_pub` | دالة |
| `هسلمس_لمس_LMS_بريف_سيجن` | `hsslms.lms.LMS_Priv.sign` | دالة |
| `هسلمس_لمس_LMS_بوب` | `hsslms.lms.LMS_Pub` | دالة |
| `هسلمس_لمس_LMS_بوب_جلب_بوبكي` | `hsslms.lms.LMS_Pub.get_pubkey` | دالة |
| `هسلمس_لمس_LMS_بوب_فيريفي` | `hsslms.lms.LMS_Pub.verify` | دالة |
| `هسلمس_لمس_LMS_بوب_معلومات` | `hsslms.lms.LMS_Pub.info` | دالة |
| `هسلمس_لمسورابير_LMS_غلاف_بريف` | `hsslms.lmswrapper.LMS_Wrapper_Priv` | دالة |
| `هسلمس_لمسورابير_LMS_غلاف_بريف_ساف` | `hsslms.lmswrapper.LMS_Wrapper_Priv.save` | دالة |
| `هسلمس_لمسورابير_LMS_غلاف_بريف_سيجن` | `hsslms.lmswrapper.LMS_Wrapper_Priv.sign` | دالة |
| `هسلمس_لمسورابير_LMS_غلاف_بريف_فروم_ملف` | `hsslms.lmswrapper.LMS_Wrapper_Priv.from_file` | دالة |
| `هسلمس_لمسورابير_LMS_غلاف_بريف_فيريفي` | `hsslms.lmswrapper.LMS_Wrapper_Priv.verify` | دالة |
| `هسلمس_لمسورابير_كدف` | `hsslms.lmswrapper.kdf` | دالة |
| `هسلمس_لموتس_LM_OTS_بريف` | `hsslms.lmots.LM_OTS_Priv` | دالة |
| `هسلمس_لموتس_LM_OTS_بريف_جين_بوب` | `hsslms.lmots.LM_OTS_Priv.gen_pub` | دالة |
| `هسلمس_لموتس_LM_OTS_بريف_جين_بوب_K` | `hsslms.lmots.LM_OTS_Priv.gen_pub_K` | دالة |
| `هسلمس_لموتس_LM_OTS_بريف_سيجن` | `hsslms.lmots.LM_OTS_Priv.sign` | دالة |
| `هسلمس_لموتس_LM_OTS_بوب` | `hsslms.lmots.LM_OTS_Pub` | دالة |
| `هسلمس_لموتس_LM_OTS_بوب_فيريفي` | `hsslms.lmots.LM_OTS_Pub.verify` | دالة |
| `هسلمس_هس_HSS_بريف` | `hsslms.hss.HSS_Priv` | دالة |
| `هسلمس_هس_HSS_بريف_جلب_افيل_سيجناتوريس` | `hsslms.hss.HSS_Priv.get_avail_signatures` | دالة |
| `هسلمس_هس_HSS_بريف_جين_بوب` | `hsslms.hss.HSS_Priv.gen_pub` | دالة |
| `هسلمس_هس_HSS_بريف_سيجن` | `hsslms.hss.HSS_Priv.sign` | دالة |
| `هسلمس_هس_HSS_بريف_معلومات` | `hsslms.hss.HSS_Priv.info` | دالة |
| `هسلمس_هس_HSS_بوب` | `hsslms.hss.HSS_Pub` | دالة |
| `هسلمس_هس_HSS_بوب_جلب_بوبكي` | `hsslms.hss.HSS_Pub.get_pubkey` | دالة |
| `هسلمس_هس_HSS_بوب_فيريفي` | `hsslms.hss.HSS_Pub.verify` | دالة |
| `هسلمس_هس_HSS_بوب_معلومات` | `hsslms.hss.HSS_Pub.info` | دالة |
| `هسلمس_وتيلس_LMOTS_الجوريثم_TYPE` | `hsslms.utils.LMOTS_ALGORITHM_TYPE` | دالة |
| `هسلمس_وتيلس_LMS_الجوريثم_TYPE` | `hsslms.utils.LMS_ALGORITHM_TYPE` | دالة |
| `هسلمس_وتيلس_فيلور` | `hsslms.utils.FAILURE` | دالة |
| `هسلمس_وتيلس_كسم` | `hsslms.utils.cksm` | دالة |
| `هسلمس_وتيلس_كويف` | `hsslms.utils.coef` | دالة |
| `هسلمس_وتيلس_نص_تاو_32` | `hsslms.utils.strTou32` | دالة |
| `هسلمس_وتيلس_و_16_نص` | `hsslms.utils.u16str` | دالة |
| `هسلمس_وتيلس_و_32_نص` | `hsslms.utils.u32str` | دالة |
| `هسلمس_وتيلس_و_8_نص` | `hsslms.utils.u8str` | دالة |
| `هسلمس_وتيلس_ينفاليد` | `hsslms.utils.INVALID` | دالة |
| `هسلمس_بيرشس_بيرس_HSS_بريف_فيليهيدير` | `hsslms.pershss.PersHSS_Priv.FILEHEADER` | ثابت |
| `هسلمس_لمس_D_INTR` | `hsslms.lms.D_INTR` | ثابت |
| `هسلمس_لمس_D_LEAF` | `hsslms.lms.D_LEAF` | ثابت |
| `هسلمس_لمسورابير_LMS_غلاف_بريف_فيليهيدير` | `hsslms.lmswrapper.LMS_Wrapper_Priv.FILEHEADER` | ثابت |
| `هسلمس_لموتس_D_MESG` | `hsslms.lmots.D_MESG` | ثابت |
| `هسلمس_لموتس_D_PBLC` | `hsslms.lmots.D_PBLC` | ثابت |
| `هسلمس_وتيلس_D_INTR` | `hsslms.utils.D_INTR` | ثابت |
| `هسلمس_وتيلس_D_LEAF` | `hsslms.utils.D_LEAF` | ثابت |
| `هسلمس_وتيلس_D_MESG` | `hsslms.utils.D_MESG` | ثابت |
| `هسلمس_وتيلس_D_PBLC` | `hsslms.utils.D_PBLC` | ثابت |
