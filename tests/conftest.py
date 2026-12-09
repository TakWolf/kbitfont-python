from pathlib import Path

import pytest
from pytest import FixtureRequest


@pytest.fixture(scope='session')
def project_root_dir() -> Path:
    return Path(__file__).parents[1]


@pytest.fixture(scope='session')
def assets_dir(project_root_dir: Path) -> Path:
    return project_root_dir.joinpath('assets')


@pytest.fixture(
    params=[
        ('demo', 'demo.kbits'),
        ('macintosh', 'Athens.kbits'),
        ('macintosh', 'Geneva-12.kbits'),
        ('macintosh', 'New-York-14.kbits'),
    ],
    ids=repr,
)
def kbits_test_font_path(
        request: FixtureRequest,
        assets_dir: Path,
) -> Path:
    font_dir, font_file_name = request.param
    return assets_dir.joinpath(font_dir, font_file_name)


@pytest.fixture(
    params=[
        ('demo', 'demo.kbitx'),
        ('macintosh', 'Athens.kbitx'),
        ('macintosh', 'Geneva-12.kbitx'),
        ('macintosh', 'New-York-14.kbitx'),
    ],
    ids=repr,
)
def kbitx_test_font_path(
        request: FixtureRequest,
        assets_dir: Path,
) -> Path:
    font_dir, font_file_name = request.param
    return assets_dir.joinpath(font_dir, font_file_name)
