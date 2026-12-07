"""مولّد تلقائياً — مكتبة mandrill لـ APL.

مكتبة mandrill للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mandrill، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MANDRILL_FUNCS = {
    "ماندريل_IP_بروفيسيون_حد_خطأ": "mandrill.IPProvisionLimitError",
    "ماندريل_بور_ريبوتاتيون_خطأ": "mandrill.PoorReputationError",
    "ماندريل_بيمينت_ريكويريد_خطأ": "mandrill.PaymentRequiredError",
    "ماندريل_تاجس": "mandrill.Tags",
    "ماندريل_تاجس_احذف": "mandrill.Tags.delete",
    "ماندريل_تاجس_قائمة": "mandrill.Tags.list",
    "ماندريل_تاجس_كل_وقت_سيريس": "mandrill.Tags.all_time_series",
    "ماندريل_تاجس_معلومات": "mandrill.Tags.info",
    "ماندريل_تاجس_وقت_سيريس": "mandrill.Tags.time_series",
    "ماندريل_تيمبلاتيس": "mandrill.Templates",
    "ماندريل_تيمبلاتيس_أضف": "mandrill.Templates.add",
    "ماندريل_تيمبلاتيس_احذف": "mandrill.Templates.delete",
    "ماندريل_تيمبلاتيس_بوبليش": "mandrill.Templates.publish",
    "ماندريل_تيمبلاتيس_حدّث": "mandrill.Templates.update",
    "ماندريل_تيمبلاتيس_ريندير": "mandrill.Templates.render",
    "ماندريل_تيمبلاتيس_قائمة": "mandrill.Templates.list",
    "ماندريل_تيمبلاتيس_معلومات": "mandrill.Templates.info",
    "ماندريل_تيمبلاتيس_وقت_سيريس": "mandrill.Templates.time_series",
    "ماندريل_خطأ": "mandrill.Error",
    "ماندريل_ريجيكتس": "mandrill.Rejects",
    "ماندريل_ريجيكتس_أضف": "mandrill.Rejects.add",
    "ماندريل_ريجيكتس_احذف": "mandrill.Rejects.delete",
    "ماندريل_ريجيكتس_قائمة": "mandrill.Rejects.list",
    "ماندريل_سوباكاونتس": "mandrill.Subaccounts",
    "ماندريل_سوباكاونتس_أضف": "mandrill.Subaccounts.add",
    "ماندريل_سوباكاونتس_احذف": "mandrill.Subaccounts.delete",
    "ماندريل_سوباكاونتس_باوس": "mandrill.Subaccounts.pause",
    "ماندريل_سوباكاونتس_حدّث": "mandrill.Subaccounts.update",
    "ماندريل_سوباكاونتس_ريسوم": "mandrill.Subaccounts.resume",
    "ماندريل_سوباكاونتس_قائمة": "mandrill.Subaccounts.list",
    "ماندريل_سوباكاونتس_معلومات": "mandrill.Subaccounts.info",
    "ماندريل_سيرفيك_ونافيلابل_خطأ": "mandrill.ServiceUnavailableError",
    "ماندريل_سينديرس": "mandrill.Senders",
    "ماندريل_سينديرس_أضف_دومين": "mandrill.Senders.add_domain",
    "ماندريل_سينديرس_تشيك_دومين": "mandrill.Senders.check_domain",
    "ماندريل_سينديرس_دومينس": "mandrill.Senders.domains",
    "ماندريل_سينديرس_فيريفي_دومين": "mandrill.Senders.verify_domain",
    "ماندريل_سينديرس_قائمة": "mandrill.Senders.list",
    "ماندريل_سينديرس_معلومات": "mandrill.Senders.info",
    "ماندريل_سينديرس_وقت_سيريس": "mandrill.Senders.time_series",
    "ماندريل_فاليداتيون_خطأ": "mandrill.ValidationError",
    "ماندريل_ماندريل": "mandrill.Mandrill",
    "ماندريل_ماندريل_استدعاء": "mandrill.Mandrill.call",
    "ماندريل_ماندريل_اقرأ_كونفيجس": "mandrill.Mandrill.read_configs",
    "ماندريل_ماندريل_سجل": "mandrill.Mandrill.log",
    "ماندريل_ماندريل_كاست_خطأ": "mandrill.Mandrill.cast_error",
    "ماندريل_ميتاداتا": "mandrill.Metadata",
    "ماندريل_ميتاداتا_أضف": "mandrill.Metadata.add",
    "ماندريل_ميتاداتا_احذف": "mandrill.Metadata.delete",
    "ماندريل_ميتاداتا_حدّث": "mandrill.Metadata.update",
    "ماندريل_ميتاداتا_فيلد_حد_خطأ": "mandrill.MetadataFieldLimitError",
    "ماندريل_ميتاداتا_قائمة": "mandrill.Metadata.list",
    "ماندريل_ميساجيس": "mandrill.Messages",
    "ماندريل_ميساجيس_بارس": "mandrill.Messages.parse",
    "ماندريل_ميساجيس_ريستشيدول": "mandrill.Messages.reschedule",
    "ماندريل_ميساجيس_سيرتش": "mandrill.Messages.search",
    "ماندريل_ميساجيس_سيرتش_وقت_سيريس": "mandrill.Messages.search_time_series",
    "ماندريل_ميساجيس_سيند": "mandrill.Messages.send",
    "ماندريل_ميساجيس_سيند_تيمبلات": "mandrill.Messages.send_template",
    "ماندريل_ميساجيس_سيند_راو": "mandrill.Messages.send_raw",
    "ماندريل_ميساجيس_قائمة_ستشيدوليد": "mandrill.Messages.list_scheduled",
    "ماندريل_ميساجيس_كانسيل_ستشيدوليد": "mandrill.Messages.cancel_scheduled",
    "ماندريل_ميساجيس_كونتينت": "mandrill.Messages.content",
    "ماندريل_ميساجيس_معلومات": "mandrill.Messages.info",
    "ماندريل_نو_سيندينج_هيستوري_خطأ": "mandrill.NoSendingHistoryError",
    "ماندريل_ورلس": "mandrill.Urls",
    "ماندريل_ورلس_أضف_تراكينج_دومين": "mandrill.Urls.add_tracking_domain",
    "ماندريل_ورلس_تراكينج_دومينس": "mandrill.Urls.tracking_domains",
    "ماندريل_ورلس_تشيك_تراكينج_دومين": "mandrill.Urls.check_tracking_domain",
    "ماندريل_ورلس_سيرتش": "mandrill.Urls.search",
    "ماندريل_ورلس_قائمة": "mandrill.Urls.list",
    "ماندريل_ورلس_وقت_سيريس": "mandrill.Urls.time_series",
    "ماندريل_وسيرس": "mandrill.Users",
    "ماندريل_وسيرس_بينج": "mandrill.Users.ping",
    "ماندريل_وسيرس_بينج_2": "mandrill.Users.ping2",
    "ماندريل_وسيرس_سينديرس": "mandrill.Users.senders",
    "ماندريل_وسيرس_معلومات": "mandrill.Users.info",
    "ماندريل_ونكنون_IP_خطأ": "mandrill.UnknownIPError",
    "ماندريل_ونكنون_بول_خطأ": "mandrill.UnknownPoolError",
    "ماندريل_ونكنون_تراكينج_دومين_خطأ": "mandrill.UnknownTrackingDomainError",
    "ماندريل_ونكنون_تيمبلات_خطأ": "mandrill.UnknownTemplateError",
    "ماندريل_ونكنون_سوباكاونت_خطأ": "mandrill.UnknownSubaccountError",
    "ماندريل_ونكنون_سيندير_خطأ": "mandrill.UnknownSenderError",
    "ماندريل_ونكنون_ميتاداتا_فيلد_خطأ": "mandrill.UnknownMetadataFieldError",
    "ماندريل_ونكنون_ميساج_خطأ": "mandrill.UnknownMessageError",
    "ماندريل_ونكنون_ورل_خطأ": "mandrill.UnknownUrlError",
    "ماندريل_ونكنون_ويبهوك_خطأ": "mandrill.UnknownWebhookError",
    "ماندريل_ونكنون_يكسبورت_خطأ": "mandrill.UnknownExportError",
    "ماندريل_ونكنون_ينباوند_دومين_خطأ": "mandrill.UnknownInboundDomainError",
    "ماندريل_ونكنون_ينباوند_راوت_خطأ": "mandrill.UnknownInboundRouteError",
    "ماندريل_وهيتيليستس": "mandrill.Whitelists",
    "ماندريل_وهيتيليستس_أضف": "mandrill.Whitelists.add",
    "ماندريل_وهيتيليستس_احذف": "mandrill.Whitelists.delete",
    "ماندريل_وهيتيليستس_قائمة": "mandrill.Whitelists.list",
    "ماندريل_ويبهوكس": "mandrill.Webhooks",
    "ماندريل_ويبهوكس_أضف": "mandrill.Webhooks.add",
    "ماندريل_ويبهوكس_احذف": "mandrill.Webhooks.delete",
    "ماندريل_ويبهوكس_حدّث": "mandrill.Webhooks.update",
    "ماندريل_ويبهوكس_قائمة": "mandrill.Webhooks.list",
    "ماندريل_ويبهوكس_معلومات": "mandrill.Webhooks.info",
    "ماندريل_يبس": "mandrill.Ips",
    "ماندريل_يبس_إنشاء_بول": "mandrill.Ips.create_pool",
    "ماندريل_يبس_احذف": "mandrill.Ips.delete",
    "ماندريل_يبس_احذف_بول": "mandrill.Ips.delete_pool",
    "ماندريل_يبس_بدء_وارموب": "mandrill.Ips.start_warmup",
    "ماندريل_يبس_بروفيسيون": "mandrill.Ips.provision",
    "ماندريل_يبس_بول_معلومات": "mandrill.Ips.pool_info",
    "ماندريل_يبس_تشيك_كوستوم_دنس": "mandrill.Ips.check_custom_dns",
    "ماندريل_يبس_ضبط_بول": "mandrill.Ips.set_pool",
    "ماندريل_يبس_ضبط_كوستوم_دنس": "mandrill.Ips.set_custom_dns",
    "ماندريل_يبس_قائمة": "mandrill.Ips.list",
    "ماندريل_يبس_قائمة_بولس": "mandrill.Ips.list_pools",
    "ماندريل_يبس_كانسيل_وارموب": "mandrill.Ips.cancel_warmup",
    "ماندريل_يبس_معلومات": "mandrill.Ips.info",
    "ماندريل_يكسبورتس": "mandrill.Exports",
    "ماندريل_يكسبورتس_اكتيفيتي": "mandrill.Exports.activity",
    "ماندريل_يكسبورتس_ريجيكتس": "mandrill.Exports.rejects",
    "ماندريل_يكسبورتس_قائمة": "mandrill.Exports.list",
    "ماندريل_يكسبورتس_معلومات": "mandrill.Exports.info",
    "ماندريل_يكسبورتس_وهيتيليست": "mandrill.Exports.whitelist",
    "ماندريل_ينباوند": "mandrill.Inbound",
    "ماندريل_ينباوند_أضف_دومين": "mandrill.Inbound.add_domain",
    "ماندريل_ينباوند_أضف_راوت": "mandrill.Inbound.add_route",
    "ماندريل_ينباوند_احذف_دومين": "mandrill.Inbound.delete_domain",
    "ماندريل_ينباوند_احذف_راوت": "mandrill.Inbound.delete_route",
    "ماندريل_ينباوند_تشيك_دومين": "mandrill.Inbound.check_domain",
    "ماندريل_ينباوند_حدّث_راوت": "mandrill.Inbound.update_route",
    "ماندريل_ينباوند_دومينس": "mandrill.Inbound.domains",
    "ماندريل_ينباوند_راوتيس": "mandrill.Inbound.routes",
    "ماندريل_ينباوند_سيند_راو": "mandrill.Inbound.send_raw",
    "ماندريل_ينتيرنال": "mandrill.Internal",
    "ماندريل_ينفاليد_احذف_افتراضي_بول_خطأ": "mandrill.InvalidDeleteDefaultPoolError",
    "ماندريل_ينفاليد_احذف_نون_يمبتي_بول_خطأ": "mandrill.InvalidDeleteNonEmptyPoolError",
    "ماندريل_ينفاليد_تاج_اسم_خطأ": "mandrill.InvalidTagNameError",
    "ماندريل_ينفاليد_تيمبلات_خطأ": "mandrill.InvalidTemplateError",
    "ماندريل_ينفاليد_ريجيكت_خطأ": "mandrill.InvalidRejectError",
    "ماندريل_ينفاليد_كوستوم_DNS_بيندينج_خطأ": "mandrill.InvalidCustomDNSPendingError",
    "ماندريل_ينفاليد_كوستوم_DNS_خطأ": "mandrill.InvalidCustomDNSError",
    "ماندريل_ينفاليد_مفتاح_خطأ": "mandrill.InvalidKeyError",
    "ماندريل_ينفاليد_يمبتي_افتراضي_بول_خطأ": "mandrill.InvalidEmptyDefaultPoolError",
}

MANDRILL_CONSTS = {
    "ماندريل_ROOT": "mandrill.ROOT",
}

IMPORT_MODULES = ['mandrill']
IMPORT_CHECK = r"(?<![\w.])(?:mandrill)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MANDRILL_HELP = [
    "# mandrill - مكتبة mandrill للغة APL",
]

_MANDRILL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mandrill_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MANDRILL_CONSTS:
        return MANDRILL_CONSTS[word]
    if word in MANDRILL_FUNCS:
        return MANDRILL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MANDRILL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MANDRILL_TOKEN.sub(_mandrill_replace, text)
