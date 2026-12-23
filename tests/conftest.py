import json
from pathlib import Path
import pytest


@pytest.fixture
def fixtures_dir() -> Path:
    return Path(__file__).parent / "fixtures"


@pytest.fixture
def sample_cve_path(fixtures_dir: Path) -> Path:
    return fixtures_dir / "sample_cve.json"


@pytest.fixture
def sample_cve_data(sample_cve_path: Path) -> dict:
    with sample_cve_path.open("r", encoding="utf-8") as f:
        return json.load(f)
