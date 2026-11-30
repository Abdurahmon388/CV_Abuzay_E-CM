import pytest
from store.models import Category, Product


@pytest.mark.django_db
def test_api_and_otp_pages(client):
    cat = Category.objects.create(name="Elektronika", slug="elektronika")
    Product.objects.create(category=cat, name="Test Smartfon", base_price=2400000, description="Test")
    assert client.get('/api/v1/products/').status_code == 200
    assert client.get('/api/v1/analytics/').json()['catalog']['products'] == 1
    assert client.get('/accounts/gmail-otp/').status_code == 200
    assert client.get('/track/').status_code == 200
