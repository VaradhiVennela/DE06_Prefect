
import pytest
from transform import transform_customers


# Fixture: Reusable sample customer data
@pytest.fixture
def sample_customers():
    return [
        {"id": 1, "name": "Vennela"},
        {"id": 2, "name": "Rahul"},
        {"id": 3, "name": "Priya"}
    ]


# Test 1: Happy path
def test_happy_path(sample_customers):
    result = transform_customers(sample_customers)

    assert len(result) == 3
    assert result[0]["name"] == "Vennela"


# Test 2: Null values
def test_null_values():
    customers = [
        {"id": 1, "name": "Vennela"},
        {"id": 2, "name": None},
        {"id": None, "name": "Rahul"}
    ]

    result = transform_customers(customers)

    assert len(result) == 1
    assert result[0]["name"] == "Vennela"


# Test 3: Duplicate keys
def test_duplicate_keys():
    customers = [
        {"id": 1, "name": "Vennela"},
        {"id": 1, "name": "Vennela"},
        {"id": 2, "name": "Rahul"}
    ]

    result = transform_customers(customers)

    assert len(result) == 2
    assert result[0]["id"] == 1
    assert result[1]["id"] == 2


# Test 4: Empty input
def test_empty_input():
    customers = []

    result = transform_customers(customers)

    assert result == []


# Test 5: Single customer
def test_single_customer():
    customers = [
        {"id": 10, "name": "Anjali"}
    ]

    result = transform_customers(customers)

    assert len(result) == 1
    assert result[0]["id"] == 10
    assert result[0]["name"] == "Anjali"
