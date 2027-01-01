import subprocess


def test_arg():
    result = subprocess.check_output(
        'geomet "POINT (0.99999 0.999999)"',
        shell=True)
    expected = '{"coordinates": [0.99999, 0.999999], "type": "Point"}'
    assert result.decode('utf-8').strip() == expected


def test_stdin_implicit():
    result = subprocess.check_output(
        'echo "POINT (0.99999 0.999999)" | geomet',
        shell=True)
    expected = '{"coordinates": [0.99999, 0.999999], "type": "Point"}'
    assert result.decode('utf-8').strip() == expected


def test_stdin_explicit():
    result = subprocess.check_output(
        'echo "POINT (0.99999 0.999999)" | geomet -',
        shell=True)
    expected = '{"coordinates": [0.99999, 0.999999], "type": "Point"}'
    assert result.decode('utf-8').strip() == expected


def test_wkb_output():
    result = subprocess.check_output(
        ['geomet', '--wkb', 'POINT (1 2)'])
    assert result == b'00000000013ff00000000000004000000000000000\n'


def test_precision_3d():
    result = subprocess.check_output(
        ['geomet', '--precision', '1', 'POINT Z (1.26 2.34 3.48)'])
    expected = '{"coordinates": [1.3, 2.3, 3.5], "type": "Point"}'
    assert result.decode('utf-8').strip() == expected
