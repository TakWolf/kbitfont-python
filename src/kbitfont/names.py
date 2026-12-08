from __future__ import annotations

from collections import UserDict
from collections.abc import Mapping
from copy import copy, deepcopy
from typing import Any

_NAME_ID_COPYRIGHT = 0
_NAME_ID_FAMILY = 1
_NAME_ID_STYLE = 2
_NAME_ID_UNIQUE_ID = 3
_NAME_ID_FAMILY_AND_STYLE = 4
_NAME_ID_VERSION = 5
_NAME_ID_POSTSCRIPT = 6
_NAME_ID_TRADEMARK = 7
_NAME_ID_MANUFACTURER = 8
_NAME_ID_DESIGNER = 9
_NAME_ID_DESCRIPTION = 10
_NAME_ID_VENDOR_URL = 11
_NAME_ID_DESIGNER_URL = 12
_NAME_ID_LICENSE_DESCRIPTION = 13
_NAME_ID_LICENSE_URL = 14
_NAME_ID_WINDOWS_FAMILY = 16
_NAME_ID_WINDOWS_STYLE = 17
_NAME_ID_MACOS_FAMILY_AND_STYLE = 18
_NAME_ID_SAMPLE_TEXT = 19
_NAME_ID_POSTSCRIPT_CID = 20
_NAME_ID_WWS_FAMILY = 21
_NAME_ID_WWS_STYLE = 22


class KbitNames(UserDict[int, str]):
    def __init__(self, names: Mapping[int, str] | None = None) -> None:
        super().__init__(names)

    def __setitem__(self, key: object, item: object) -> None:
        if not isinstance(key, int):
            raise TypeError("key must be 'int'")

        if item is None:
            self.pop(key, None)
            return

        if not isinstance(item, str):
            raise TypeError("value must be 'str'")

        super().__setitem__(key, item)

    def __copy__(self) -> KbitNames:
        return KbitNames(self.data)

    def __deepcopy__(self, memo: dict[int, Any]) -> KbitNames:
        return copy(self)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, KbitNames):
            return NotImplemented
        return super().__eq__(other)

    @property
    def copyright(self) -> str | None:
        return self.get(_NAME_ID_COPYRIGHT)

    @copyright.setter
    def copyright(self, value: str | None) -> None:
        self[_NAME_ID_COPYRIGHT] = value

    @property
    def family(self) -> str | None:
        return self.get(_NAME_ID_FAMILY)

    @family.setter
    def family(self, value: str | None) -> None:
        self[_NAME_ID_FAMILY] = value

    @property
    def style(self) -> str | None:
        return self.get(_NAME_ID_STYLE)

    @style.setter
    def style(self, value: str | None) -> None:
        self[_NAME_ID_STYLE] = value

    @property
    def unique_id(self) -> str | None:
        return self.get(_NAME_ID_UNIQUE_ID)

    @unique_id.setter
    def unique_id(self, value: str | None) -> None:
        self[_NAME_ID_UNIQUE_ID] = value

    @property
    def family_and_style(self) -> str | None:
        return self.get(_NAME_ID_FAMILY_AND_STYLE)

    @family_and_style.setter
    def family_and_style(self, value: str | None) -> None:
        self[_NAME_ID_FAMILY_AND_STYLE] = value

    @property
    def version(self) -> str | None:
        return self.get(_NAME_ID_VERSION)

    @version.setter
    def version(self, value: str | None) -> None:
        self[_NAME_ID_VERSION] = value

    @property
    def postscript(self) -> str | None:
        return self.get(_NAME_ID_POSTSCRIPT)

    @postscript.setter
    def postscript(self, value: str | None) -> None:
        self[_NAME_ID_POSTSCRIPT] = value

    @property
    def trademark(self) -> str | None:
        return self.get(_NAME_ID_TRADEMARK)

    @trademark.setter
    def trademark(self, value: str | None) -> None:
        self[_NAME_ID_TRADEMARK] = value

    @property
    def manufacturer(self) -> str | None:
        return self.get(_NAME_ID_MANUFACTURER)

    @manufacturer.setter
    def manufacturer(self, value: str | None) -> None:
        self[_NAME_ID_MANUFACTURER] = value

    @property
    def designer(self) -> str | None:
        return self.get(_NAME_ID_DESIGNER)

    @designer.setter
    def designer(self, value: str | None) -> None:
        self[_NAME_ID_DESIGNER] = value

    @property
    def description(self) -> str | None:
        return self.get(_NAME_ID_DESCRIPTION)

    @description.setter
    def description(self, value: str | None) -> None:
        self[_NAME_ID_DESCRIPTION] = value

    @property
    def vendor_url(self) -> str | None:
        return self.get(_NAME_ID_VENDOR_URL)

    @vendor_url.setter
    def vendor_url(self, value: str | None) -> None:
        self[_NAME_ID_VENDOR_URL] = value

    @property
    def designer_url(self) -> str | None:
        return self.get(_NAME_ID_DESIGNER_URL)

    @designer_url.setter
    def designer_url(self, value: str | None) -> None:
        self[_NAME_ID_DESIGNER_URL] = value

    @property
    def license_description(self) -> str | None:
        return self.get(_NAME_ID_LICENSE_DESCRIPTION)

    @license_description.setter
    def license_description(self, value: str | None) -> None:
        self[_NAME_ID_LICENSE_DESCRIPTION] = value

    @property
    def license_url(self) -> str | None:
        return self.get(_NAME_ID_LICENSE_URL)

    @license_url.setter
    def license_url(self, value: str | None) -> None:
        self[_NAME_ID_LICENSE_URL] = value

    @property
    def windows_family(self) -> str | None:
        return self.get(_NAME_ID_WINDOWS_FAMILY)

    @windows_family.setter
    def windows_family(self, value: str | None) -> None:
        self[_NAME_ID_WINDOWS_FAMILY] = value

    @property
    def windows_style(self) -> str | None:
        return self.get(_NAME_ID_WINDOWS_STYLE)

    @windows_style.setter
    def windows_style(self, value: str | None) -> None:
        self[_NAME_ID_WINDOWS_STYLE] = value

    @property
    def macos_family_and_style(self) -> str | None:
        return self.get(_NAME_ID_MACOS_FAMILY_AND_STYLE)

    @macos_family_and_style.setter
    def macos_family_and_style(self, value: str | None) -> None:
        self[_NAME_ID_MACOS_FAMILY_AND_STYLE] = value

    @property
    def sample_text(self) -> str | None:
        return self.get(_NAME_ID_SAMPLE_TEXT)

    @sample_text.setter
    def sample_text(self, value: str | None) -> None:
        self[_NAME_ID_SAMPLE_TEXT] = value

    @property
    def postscript_cid(self) -> str | None:
        return self.get(_NAME_ID_POSTSCRIPT_CID)

    @postscript_cid.setter
    def postscript_cid(self, value: str | None) -> None:
        self[_NAME_ID_POSTSCRIPT_CID] = value

    @property
    def wws_family(self) -> str | None:
        return self.get(_NAME_ID_WWS_FAMILY)

    @wws_family.setter
    def wws_family(self, value: str | None) -> None:
        self[_NAME_ID_WWS_FAMILY] = value

    @property
    def wws_style(self) -> str | None:
        return self.get(_NAME_ID_WWS_STYLE)

    @wws_style.setter
    def wws_style(self, value: str | None) -> None:
        self[_NAME_ID_WWS_STYLE] = value

    def copy(self) -> KbitNames:
        return copy(self)

    def deepcopy(self) -> KbitNames:
        return deepcopy(self)
