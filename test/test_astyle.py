# SPDX-FileCopyrightText: 2022 Ivan Grokhotkov <ivan@igrr.me>
# SPDX-License-Identifier: MIT
import pytest

from astyle_py import Astyle, AstyleError


def test_version():
    obj = Astyle()
    assert obj.version() == '3.1'

    obj = Astyle(version='3.4.7')
    assert obj.version() == '3.4.7'

    with pytest.raises(ValueError):
        Astyle(version='1.2.3')


@pytest.mark.parametrize('version', ['3.1', '3.4.7'])
def test_format_non_ascii(version):
    obj = Astyle(version=version)
    obj.set_options('--style=allman')
    formatted = obj.format('int main() { return 0; } // äöü € 😀\n')
    assert formatted == 'int main()\n{\n    return 0;    // äöü € 😀\n}\n'


def test_format_large():
    # Large enough for the WebAssembly memory to grow while formatting
    obj = Astyle()
    obj.set_options('--style=allman')
    source = ''.join(
        'void f{0}() {{ int x = {0}; }} // ü\n'.format(i) for i in range(20000)
    )
    expected = ''.join(
        'void f{0}()\n{{\n    int x = {0};    // ü\n}}\n'.format(i)
        for i in range(20000)
    )
    assert obj.format(source) == expected


def test_astyle_invalid_option():
    obj = Astyle()
    obj.set_options('--invalid-option')
    with pytest.raises(AstyleError):
        obj.format('int main() {}')
