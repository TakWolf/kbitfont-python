from pathlib import Path

from kbitfont import KbitFont


def test_load_save_kbits(kbits_test_font_path: Path, tmp_path: Path) -> None:
    save_path = tmp_path.joinpath(kbits_test_font_path.name)
    font = KbitFont.load_kbits(kbits_test_font_path)
    font.save_kbits(save_path)
    assert kbits_test_font_path.read_bytes() == save_path.read_bytes()


def test_load_save_kbitx(kbitx_test_font_path: Path, tmp_path: Path) -> None:
    save_path = tmp_path.joinpath(kbitx_test_font_path.name)
    font = KbitFont.load_kbitx(kbitx_test_font_path)
    font.save_kbitx(save_path)
    assert kbitx_test_font_path.read_bytes().replace(b'\r\n', b'\n') == save_path.read_bytes()


def test_parse_dump_kbits(kbits_test_font_path: Path) -> None:
    data = kbits_test_font_path.read_bytes()
    font = KbitFont.parse_kbits(data)
    assert font.dump_kbits_to_bytes() == data


def test_parse_dump_kbitx(kbitx_test_font_path: Path) -> None:
    data = kbitx_test_font_path.read_bytes()
    font = KbitFont.parse_kbitx(data)
    assert font.dump_kbitx_to_bytes() == data.replace(b'\r\n', b'\n')
