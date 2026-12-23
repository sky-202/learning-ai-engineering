import pytest
from pydantic import ValidationError

from parse import parse_answer


def test_good_answer():
    result = parse_answer('{"category": "billing", "priority": -1}')
    assert result.category == "billing"


def test_sentence_is_rejected():
    # a plain sentence is not valid, so parsing it must raise
    with pytest.raises(ValidationError):
        parse_answer("I am not sure how to sort this one.")

# each answer breaks a different rule: unknown category, priority above 5, missing priority
@pytest.mark.parametrize("answer", [
    '{"category": "sales", "priority": 4}',
    '{"category": "billing", "priority": 9}',
    '{"category": "billing"}',
    '{"category": "billing", "priority": "high"}',
    '{"category": "billing", "priority": "8"}'
])

def test_bad_values_are_rejected(answer):
    with pytest.raises(ValidationError):
        parse_answer(answer)
