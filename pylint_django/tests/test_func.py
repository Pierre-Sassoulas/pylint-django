from __future__ import annotations

import os
import pickle
import sys
from pathlib import Path

import pytest
from pylint.lint import PyLinter
from pylint.testutils.functional_v2 import functional_tests

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "pylint_django.tests.settings")

TESTS_DIR = Path(__file__).parent
REPOSITORY_ROOT = TESTS_DIR.parent.parent
# The Django app and models package listed in the test settings
DJANGO_SUPPORT_DIR = TESTS_DIR / "input"
FUNCTIONAL_DIR = TESTS_DIR / "functional"

sys.path += [str(p.absolute()) for p in (TESTS_DIR, REPOSITORY_ROOT, DJANGO_SUPPORT_DIR)]

test_everything = functional_tests(
    FUNCTIONAL_DIR, args=["--load-plugins=pylint_django"], exclude=["migrations/*"]
)
test_migrations_plugin = functional_tests(
    FUNCTIONAL_DIR / "migrations",
    args=["--load-plugins=pylint_django,pylint_django.checkers.migrations"],
)


@pytest.mark.skip  # TODO currently skipped because ArgParser which pylint uses is not pickable.
def test_linter_should_be_pickleable_with_pylint_django_plugin_installed():
    linter = PyLinter()
    linter.load_plugin_modules(["pylint_django", "pylint_django.checkers.migrations"])
    pickle.dumps(linter)
