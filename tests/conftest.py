import pytest

from app.modules.servers.service import clear_servers


@pytest.fixture(autouse=True)
def reset_servers():
    clear_servers()
