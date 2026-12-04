"""مولّد تلقائياً — مكتبة molecule_plugins لـ APL.

مكتبة molecule_plugins للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية molecule_plugins، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOLECULE_PLUGINS_FUNCS = {
    "موليكول_بلوجينس_ازور_دريفير_ازور": "molecule_plugins.azure.driver.Azure",
    "موليكول_بلوجينس_ازور_دريفير_ازور_انسيبل_كونيكتيون_خيارات": "molecule_plugins.azure.driver.Azure.ansible_connection_options",
    "موليكول_بلوجينس_ازور_دريفير_ازور_تيمبلات_دير": "molecule_plugins.azure.driver.Azure.template_dir",
    "موليكول_بلوجينس_ازور_دريفير_ازور_سانيتي_تشيكس": "molecule_plugins.azure.driver.Azure.sanity_checks",
    "موليكول_بلوجينس_ازور_دريفير_ازور_لوجين_خيارات": "molecule_plugins.azure.driver.Azure.login_options",
    "موليكول_بلوجينس_بودمان_دريفير_بودمان": "molecule_plugins.podman.driver.Podman",
    "موليكول_بلوجينس_بودمان_دريفير_بودمان_انسيبل_كونيكتيون_خيارات": "molecule_plugins.podman.driver.Podman.ansible_connection_options",
    "موليكول_بلوجينس_بودمان_دريفير_بودمان_ريسيت": "molecule_plugins.podman.driver.Podman.reset",
    "موليكول_بلوجينس_بودمان_دريفير_بودمان_سانيتي_تشيكس": "molecule_plugins.podman.driver.Podman.sanity_checks",
    "موليكول_بلوجينس_بودمان_دريفير_بودمان_ستشيما_ملف": "molecule_plugins.podman.driver.Podman.schema_file",
    "موليكول_بلوجينس_بودمان_دريفير_بودمان_لوجين_خيارات": "molecule_plugins.podman.driver.Podman.login_options",
    "موليكول_بلوجينس_جك_دريفير_GCE": "molecule_plugins.gce.driver.GCE",
    "موليكول_بلوجينس_جك_دريفير_GCE_انسيبل_كونيكتيون_خيارات": "molecule_plugins.gce.driver.GCE.ansible_connection_options",
    "موليكول_بلوجينس_جك_دريفير_GCE_تيمبلات_دير": "molecule_plugins.gce.driver.GCE.template_dir",
    "موليكول_بلوجينس_جك_دريفير_GCE_سانيتي_تشيكس": "molecule_plugins.gce.driver.GCE.sanity_checks",
    "موليكول_بلوجينس_جك_دريفير_GCE_لوجين_خيارات": "molecule_plugins.gce.driver.GCE.login_options",
    "موليكول_بلوجينس_دوكير_دريفير_دوكير": "molecule_plugins.docker.driver.Docker",
    "موليكول_بلوجينس_دوكير_دريفير_دوكير_انسيبل_كونيكتيون_خيارات": "molecule_plugins.docker.driver.Docker.ansible_connection_options",
    "موليكول_بلوجينس_دوكير_دريفير_دوكير_ريسيت": "molecule_plugins.docker.driver.Docker.reset",
    "موليكول_بلوجينس_دوكير_دريفير_دوكير_سانيتي_تشيكس": "molecule_plugins.docker.driver.Docker.sanity_checks",
    "موليكول_بلوجينس_دوكير_دريفير_دوكير_ستشيما_ملف": "molecule_plugins.docker.driver.Docker.schema_file",
    "موليكول_بلوجينس_دوكير_دريفير_دوكير_لوجين_خيارات": "molecule_plugins.docker.driver.Docker.login_options",
    "موليكول_بلوجينس_فاجرانت_دريفير_فاجرانت": "molecule_plugins.vagrant.driver.Vagrant",
    "موليكول_بلوجينس_فاجرانت_دريفير_فاجرانت_انسيبل_كونيكتيون_خيارات": "molecule_plugins.vagrant.driver.Vagrant.ansible_connection_options",
    "موليكول_بلوجينس_فاجرانت_دريفير_فاجرانت_تيمبلات_دير": "molecule_plugins.vagrant.driver.Vagrant.template_dir",
    "موليكول_بلوجينس_فاجرانت_دريفير_فاجرانت_سانيتي_تشيكس": "molecule_plugins.vagrant.driver.Vagrant.sanity_checks",
    "موليكول_بلوجينس_فاجرانت_دريفير_فاجرانت_لوجين_خيارات": "molecule_plugins.vagrant.driver.Vagrant.login_options",
    "موليكول_بلوجينس_كونتينيرس_دريفير_كونتينير": "molecule_plugins.containers.driver.Container",
    "موليكول_بلوجينس_كونتينيرس_دريفير_كونتينير_ستشيما_ملف": "molecule_plugins.containers.driver.Container.schema_file",
    "موليكول_بلوجينس_وبينستاك_دريفير_وبينستاك": "molecule_plugins.openstack.driver.Openstack",
    "موليكول_بلوجينس_وبينستاك_دريفير_وبينستاك_انسيبل_كونيكتيون_خيارات": "molecule_plugins.openstack.driver.Openstack.ansible_connection_options",
    "موليكول_بلوجينس_وبينستاك_دريفير_وبينستاك_تيمبلات_دير": "molecule_plugins.openstack.driver.Openstack.template_dir",
    "موليكول_بلوجينس_وبينستاك_دريفير_وبينستاك_سانيتي_تشيكس": "molecule_plugins.openstack.driver.Openstack.sanity_checks",
    "موليكول_بلوجينس_وبينستاك_دريفير_وبينستاك_لوجين_خيارات": "molecule_plugins.openstack.driver.Openstack.login_options",
    "موليكول_بلوجينس_يك_2_دريفير_EC2": "molecule_plugins.ec2.driver.EC2",
    "موليكول_بلوجينس_يك_2_دريفير_EC2_انسيبل_كونيكتيون_خيارات": "molecule_plugins.ec2.driver.EC2.ansible_connection_options",
    "موليكول_بلوجينس_يك_2_دريفير_EC2_تيمبلات_دير": "molecule_plugins.ec2.driver.EC2.template_dir",
    "موليكول_بلوجينس_يك_2_دريفير_EC2_سانيتي_تشيكس": "molecule_plugins.ec2.driver.EC2.sanity_checks",
    "موليكول_بلوجينس_يك_2_دريفير_EC2_لوجين_خيارات": "molecule_plugins.ec2.driver.EC2.login_options",
}

MOLECULE_PLUGINS_CONSTS = {
    "موليكول_بلوجينس_بودمان_دريفير_RC_SETUP_ERROR": "molecule_plugins.podman.driver.RC_SETUP_ERROR",
    "موليكول_بلوجينس_يك_2_دريفير_HAS_BOTO3": "molecule_plugins.ec2.driver.HAS_BOTO3",
    "موليكول_بلوجينس_يك_2_دريفير_HAS_كريبتوجرافي": "molecule_plugins.ec2.driver.HAS_CRYPTOGRAPHY",
}

IMPORT_MODULES = ['molecule_plugins', 'molecule_plugins.azure.driver', 'molecule_plugins.containers.driver', 'molecule_plugins.docker.driver', 'molecule_plugins.ec2.driver', 'molecule_plugins.gce.driver', 'molecule_plugins.openstack.driver', 'molecule_plugins.podman.driver', 'molecule_plugins.vagrant.driver']
IMPORT_CHECK = r"(?<![\w.])(?:molecule_plugins)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOLECULE_PLUGINS_HELP = [
    "# molecule_plugins - مكتبة molecule_plugins للغة APL",
]

_MOLECULE_PLUGINS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _molecule_plugins_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOLECULE_PLUGINS_CONSTS:
        return MOLECULE_PLUGINS_CONSTS[word]
    if word in MOLECULE_PLUGINS_FUNCS:
        return MOLECULE_PLUGINS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOLECULE_PLUGINS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOLECULE_PLUGINS_TOKEN.sub(_molecule_plugins_replace, text)
