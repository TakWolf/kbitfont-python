from collections.abc import Sequence
from typing import Final, BinaryIO
from xml.etree import ElementTree as ET

TAG_ROOT: Final = 'kbits'
TAG_PROP: Final = 'prop'
TAG_NAME: Final = 'name'
TAG_GLYPH: Final = 'g'
TAG_KERN: Final = 'k'

ATTR_ID: Final = 'id'
ATTR_VALUE: Final = 'value'
ATTR_UNICODE: Final = 'u'
ATTR_NAME: Final = 'n'
ATTR_X: Final = 'x'
ATTR_Y: Final = 'y'
ATTR_ADVANCE: Final = 'w'
ATTR_DATA: Final = 'd'
ATTR_LEFT_UNICODE: Final = 'lu'
ATTR_LEFT_NAME: Final = 'ln'
ATTR_RIGHT_UNICODE: Final = 'ru'
ATTR_RIGHT_NAME: Final = 'rn'
ATTR_OFFSET: Final = 'o'

PROP_EM_ASCENT: Final = 'emAscent'
PROP_EM_DESCENT: Final = 'emDescent'
PROP_LINE_ASCENT: Final = 'lineAscent'
PROP_LINE_DESCENT: Final = 'lineDescent'
PROP_LINE_GAP: Final = 'lineGap'
PROP_X_HEIGHT: Final = 'xHeight'
PROP_CAP_HEIGHT: Final = 'capHeight'
PROP_NEW_GLYPH_WIDTH: Final = 'newGlyphWidth'

XML_HEADER: Final = b'<?xml version="1.0" encoding="UTF-8"?>\n'
XML_DOCTYPE: Final = f'<!DOCTYPE {TAG_ROOT} PUBLIC "-//Kreative//DTD BitsNPicasBitmap 1.0//EN" "http://www.kreativekorp.com/dtd/kbitx.dtd">\n'.encode()
XML_ROOT_START: Final = f'<{TAG_ROOT}>\n'.encode()
XML_ROOT_CLOSE: Final = f'</{TAG_ROOT}>\n'.encode()


def get_attr_str(node: ET.Element, key: str, default: str | None = None) -> str | None:
    value = node.get(key)
    if value is None:
        return default
    return value.strip()


def get_attr_int(node: ET.Element, key: str, default: int | None = None) -> int | None:
    value = get_attr_str(node, key)
    if value is None:
        return default
    try:
        return int(value)
    except ValueError:
        return default


def write_xml_tag_line(stream: BinaryIO, tag: str, attrs: Sequence[tuple[str, int | str]]) -> None:
    stream.write(b'<')
    stream.write(tag.encode())
    for key, value in attrs:
        if not isinstance(value, str):
            value = str(value)
        value = value.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#39;')

        stream.write(b' ')
        stream.write(key.encode())
        stream.write(b'="')
        stream.write(value.encode())
        stream.write(b'"')
    stream.write(b'/>\n')
