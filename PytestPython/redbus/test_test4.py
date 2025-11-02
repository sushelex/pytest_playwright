import pytest


@pytest.mark.smoke
def test_conftestfixture(conftestFixture):
    print("inside conf test fixture")