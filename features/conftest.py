import pytest

@pytest.fixture
def context():
    """
    Shared dictionary for storing step data between steps.
    """
    return {}