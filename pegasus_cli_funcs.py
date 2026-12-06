"""مولّد تلقائياً — مكتبة pegasus_cli لـ APL.

مكتبة pegasus_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pegasus_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PEGASUS_CLI_FUNCS = {
    "بيجاسوس_كلي_ابي_كلينت_بيجاسوس_ابي_خطأ": "pegasus_cli.api_client.PegasusApiError",
    "بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت": "pegasus_cli.api_client.PegasusClient",
    "بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_إنشاء_بروجيكت": "pegasus_cli.api_client.PegasusClient.create_project",
    "بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_بوش_إلى_جيثوب": "pegasus_cli.api_client.PegasusClient.push_to_github",
    "بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_بول_تاسك": "pegasus_cli.api_client.PegasusClient.poll_task",
    "بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_جلب_بروجيكت": "pegasus_cli.api_client.PegasusClient.get_project",
    "بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_جلب_تاسك_ستاتوس": "pegasus_cli.api_client.PegasusClient.get_task_status",
    "بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_جلب_ستشيما": "pegasus_cli.api_client.PegasusClient.get_schema",
    "بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_حدّث_بروجيكت": "pegasus_cli.api_client.PegasusClient.update_project",
    "بيجاسوس_كلي_ابي_كلينت_بيجاسوس_كلينت_قائمة_بروجيكتس": "pegasus_cli.api_client.PegasusClient.list_projects",
    "بيجاسوس_كلي_جينجا_جلب_تيمبلات_ينف": "pegasus_cli.jinja.get_template_env",
    "بيجاسوس_كلي_جينيرات_ريندير_كوكيكوتير": "pegasus_cli.generate.render_cookiecutter",
    "بيجاسوس_كلي_ديفيك_لوجين_انتظار_فور_ابي_مفتاح": "pegasus_cli.device_login.wait_for_api_key",
    "بيجاسوس_كلي_ديفيك_لوجين_بدء_ديفيك_لوجين": "pegasus_cli.device_login.start_device_login",
    "بيجاسوس_كلي_روف_شغّل_روف_فورمات": "pegasus_cli.ruff.run_ruff_format",
    "بيجاسوس_كلي_ستارتاب_حمّل_إعداد": "pegasus_cli.startapp.load_config",
    "بيجاسوس_كلي_ستارتاب_فاليدات_اسم": "pegasus_cli.startapp.validate_name",
    "بيجاسوس_كلي_ستارتاب_فاليدات_موديل_اسم": "pegasus_cli.startapp.validate_model_name",
    "بيجاسوس_كلي_كريدينتيالس_جلب_أساس_ورل": "pegasus_cli.credentials.get_base_url",
    "بيجاسوس_كلي_كريدينتيالس_جلب_ابي_مفتاح": "pegasus_cli.credentials.get_api_key",
    "بيجاسوس_كلي_كريدينتيالس_ساف_ابي_مفتاح": "pegasus_cli.credentials.save_api_key",
    "بيجاسوس_كلي_مونكيباتش_باتش_إنشاء_ينف_ويث_كونتيكست": "pegasus_cli.monkeypatch.patch_create_env_with_context",
    "بيجاسوس_كلي_مونكيباتش_باتش_جد_تيمبلات": "pegasus_cli.monkeypatch.patch_find_template",
    "بيجاسوس_كلي_مونكيباتش_باتش_كوكيكوتير": "pegasus_cli.monkeypatch.patch_cookiecutter",
    "بيجاسوس_كلي_ميجرات_كس_بارس_تيلويند_كس": "pegasus_cli.migrate_css.parse_tailwind_css",
    "بيجاسوس_كلي_ميجرات_كس_بويلد_باتيرن": "pegasus_cli.migrate_css.build_pattern",
    "بيجاسوس_كلي_ميجرات_كس_تكرار_فيليس": "pegasus_cli.migrate_css.iter_files",
    "بيجاسوس_كلي_ميجرات_كس_جد_ديفينيد_كلاسيس": "pegasus_cli.migrate_css.find_defined_classes",
    "بيجاسوس_كلي_ميجرات_كس_ميجرات_ملف": "pegasus_cli.migrate_css.migrate_file",
    "بيجاسوس_كلي_ينستال_أضف_إلى_ورلباتيرنس": "pegasus_cli.install.add_to_urlpatterns",
    "بيجاسوس_كلي_ينستال_أضف_إلى_ينستاليد_ابس": "pegasus_cli.install.add_to_installed_apps",
    "بيجاسوس_كلي_ينستال_جد_سيتينجس_فروم_ماناج_بي": "pegasus_cli.install.find_settings_from_manage_py",
}

PEGASUS_CLI_CONSTS = {
    "بيجاسوس_كلي_بروجيكتس_ENV_VAR": "pegasus_cli.projects.ENV_VAR",
    "بيجاسوس_كلي_جينجا_END": "pegasus_cli.jinja.END",
    "بيجاسوس_كلي_جينجا_OEND": "pegasus_cli.jinja.OEND",
    "بيجاسوس_كلي_جينجا_START": "pegasus_cli.jinja.START",
    "بيجاسوس_كلي_جينجا_وستارت": "pegasus_cli.jinja.OSTART",
    "بيجاسوس_كلي_ستارتاب_MIN_HTMX_MAJOR_فيرسيون": "pegasus_cli.startapp.MIN_HTMX_MAJOR_VERSION",
    "بيجاسوس_كلي_كريدينتيالس_BASE_URL_ENV_VAR": "pegasus_cli.credentials.BASE_URL_ENV_VAR",
    "بيجاسوس_كلي_كريدينتيالس_ENV_VAR": "pegasus_cli.credentials.ENV_VAR",
    "بيجاسوس_كلي_كريدينتيالس_افتراضي_BASE_URL": "pegasus_cli.credentials.DEFAULT_BASE_URL",
    "بيجاسوس_كلي_ميجرات_كس_افتراضي_CSS_FILE": "pegasus_cli.migrate_css.DEFAULT_CSS_FILE",
}

IMPORT_MODULES = ['pegasus_cli', 'pegasus_cli.api_client', 'pegasus_cli.credentials', 'pegasus_cli.device_login', 'pegasus_cli.generate', 'pegasus_cli.install', 'pegasus_cli.jinja', 'pegasus_cli.migrate_css', 'pegasus_cli.monkeypatch', 'pegasus_cli.projects', 'pegasus_cli.ruff', 'pegasus_cli.startapp']
IMPORT_CHECK = r"(?<![\w.])(?:pegasus_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PEGASUS_CLI_HELP = [
    "# pegasus_cli - مكتبة pegasus_cli للغة APL",
]

_PEGASUS_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pegasus_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PEGASUS_CLI_CONSTS:
        return PEGASUS_CLI_CONSTS[word]
    if word in PEGASUS_CLI_FUNCS:
        return PEGASUS_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PEGASUS_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PEGASUS_CLI_TOKEN.sub(_pegasus_cli_replace, text)
