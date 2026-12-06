# مكتبة pegasus_cli للغة APL

مكتبة pegasus_cli للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pegasus_cli`.

## التثبيت

```
عمار مكتبة تحميل pegasus_cli
```

أو من داخل مشروعك:

```apl
استورد pegasus_cli
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pegasus_cli`، فلازم تكون متسطبة:

```
pip install pegasus-cli
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 32، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيجاسوس_كلي_ابي_كلينت_بيجاسوس_ابي_خطأ` | `pegasus_cli.api_client.PegasusApiError` | دالة |
| `بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت` | `pegasus_cli.api_client.PegasusClient` | دالة |
| `بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_إنشاء_بروجيكت` | `pegasus_cli.api_client.PegasusClient.create_project` | دالة |
| `بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_بوش_إلى_جيثوب` | `pegasus_cli.api_client.PegasusClient.push_to_github` | دالة |
| `بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_بول_تاسك` | `pegasus_cli.api_client.PegasusClient.poll_task` | دالة |
| `بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_جلب_بروجيكت` | `pegasus_cli.api_client.PegasusClient.get_project` | دالة |
| `بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_جلب_تاسك_ستاتوس` | `pegasus_cli.api_client.PegasusClient.get_task_status` | دالة |
| `بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_جلب_ستشيما` | `pegasus_cli.api_client.PegasusClient.get_schema` | دالة |
| `بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_حدّث_بروجيكت` | `pegasus_cli.api_client.PegasusClient.update_project` | دالة |
| `بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_قائمة_بروجيكتس` | `pegasus_cli.api_client.PegasusClient.list_projects` | دالة |
| `بيجاسوس_كلي_جينجا_جلب_تيمبلات_ينف` | `pegasus_cli.jinja.get_template_env` | دالة |
| `بيجاسوس_كلي_جينيرات_ريندير_كوكيكوتير` | `pegasus_cli.generate.render_cookiecutter` | دالة |
| `بيجاسوس_كلي_ديفيك_لوجين_انتظار_فور_ابي_مفتاح` | `pegasus_cli.device_login.wait_for_api_key` | دالة |
| `بيجاسوس_كلي_ديفيك_لوجين_بدء_ديفيك_لوجين` | `pegasus_cli.device_login.start_device_login` | دالة |
| `بيجاسوس_كلي_روف_شغّل_روف_فورمات` | `pegasus_cli.ruff.run_ruff_format` | دالة |
| `بيجاسوس_كلي_ستارتاب_حمّل_إعداد` | `pegasus_cli.startapp.load_config` | دالة |
| `بيجاسوس_كلي_ستارتاب_فاليدات_اسم` | `pegasus_cli.startapp.validate_name` | دالة |
| `بيجاسوس_كلي_ستارتاب_فاليدات_موديل_اسم` | `pegasus_cli.startapp.validate_model_name` | دالة |
| `بيجاسوس_كلي_كريدينتيالس_جلب_أساس_ورل` | `pegasus_cli.credentials.get_base_url` | دالة |
| `بيجاسوس_كلي_كريدينتيالس_جلب_ابي_مفتاح` | `pegasus_cli.credentials.get_api_key` | دالة |
| `بيجاسوس_كلي_كريدينتيالس_ساف_ابي_مفتاح` | `pegasus_cli.credentials.save_api_key` | دالة |
| `بيجاسوس_كلي_مونكيباتش_باتش_إنشاء_ينف_ويث_كونتيكست` | `pegasus_cli.monkeypatch.patch_create_env_with_context` | دالة |
| `بيجاسوس_كلي_مونكيباتش_باتش_جد_تيمبلات` | `pegasus_cli.monkeypatch.patch_find_template` | دالة |
| `بيجاسوس_كلي_مونكيباتش_باتش_كوكيكوتير` | `pegasus_cli.monkeypatch.patch_cookiecutter` | دالة |
| `بيجاسوس_كلي_ميجرات_كس_بارس_تيلويند_كس` | `pegasus_cli.migrate_css.parse_tailwind_css` | دالة |
| `بيجاسوس_كلي_ميجرات_كس_بويلد_باتيرن` | `pegasus_cli.migrate_css.build_pattern` | دالة |
| `بيجاسوس_كلي_ميجرات_كس_تكرار_فيليس` | `pegasus_cli.migrate_css.iter_files` | دالة |
| `بيجاسوس_كلي_ميجرات_كس_جد_ديفينيد_كلاسيس` | `pegasus_cli.migrate_css.find_defined_classes` | دالة |
| `بيجاسوس_كلي_ميجرات_كس_ميجرات_ملف` | `pegasus_cli.migrate_css.migrate_file` | دالة |
| `بيجاسوس_كلي_ينستال_أضف_إلى_ورلباتيرنس` | `pegasus_cli.install.add_to_urlpatterns` | دالة |
| `بيجاسوس_كلي_ينستال_أضف_إلى_ينستاليد_ابس` | `pegasus_cli.install.add_to_installed_apps` | دالة |
| `بيجاسوس_كلي_ينستال_جد_سيتينجس_فروم_ماناج_بي` | `pegasus_cli.install.find_settings_from_manage_py` | دالة |
| `بيجاسوس_كلي_بروجيكتس_ENV_VAR` | `pegasus_cli.projects.ENV_VAR` | ثابت |
| `بيجاسوس_كلي_جينجا_END` | `pegasus_cli.jinja.END` | ثابت |
| `بيجاسوس_كلي_جينجا_OEND` | `pegasus_cli.jinja.OEND` | ثابت |
| `بيجاسوس_كلي_جينجا_START` | `pegasus_cli.jinja.START` | ثابت |
| `بيجاسوس_كلي_جينجا_وستارت` | `pegasus_cli.jinja.OSTART` | ثابت |
| `بيجاسوس_كلي_ستارتاب_MIN_HTMX_MAJOR_فيرسيون` | `pegasus_cli.startapp.MIN_HTMX_MAJOR_VERSION` | ثابت |
| `بيجاسوس_كلي_كريدينتيالس_BASE_URL_ENV_VAR` | `pegasus_cli.credentials.BASE_URL_ENV_VAR` | ثابت |
| `بيجاسوس_كلي_كريدينتيالس_ENV_VAR` | `pegasus_cli.credentials.ENV_VAR` | ثابت |
| `بيجاسوس_كلي_كريدينتيالس_افتراضي_BASE_URL` | `pegasus_cli.credentials.DEFAULT_BASE_URL` | ثابت |
| `بيجاسوس_كلي_ميجرات_كس_افتراضي_CSS_FILE` | `pegasus_cli.migrate_css.DEFAULT_CSS_FILE` | ثابت |
