"""Setup for skytools module.
"""

from setuptools import Extension, setup

import sys
import sysconfig

FT = sysconfig.get_config_var("Py_GIL_DISABLED")

if FT and sys.version_info >= (3, 15):
    MACROS = [
        ('Py_LIMITED_API', '0x030f0000'),
        ('Py_TARGET_ABI3T', '0x030f0000'),
    ]
    LIMITED_API = "cp315"
elif FT:
    MACROS = []
    LIMITED_API = None
else:
    MACROS = [('Py_LIMITED_API', '0x030a0000')]
    LIMITED_API = "cp310"

setup(
    ext_modules = [
        Extension("skytools._cquoting", ["modules/cquoting.c"],
                  define_macros=MACROS, py_limited_api=bool(LIMITED_API)),
        Extension("skytools._chashtext", ["modules/hashtext.c"],
                  define_macros=MACROS, py_limited_api=bool(LIMITED_API)),
    ],
    options = { "bdist_wheel": { "py_limited_api": LIMITED_API } }
)

