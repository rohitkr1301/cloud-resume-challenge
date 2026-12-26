from visitor_counter import increment_visitor_count
from unittest.mock import Mock

def test_increment_visitor_count():
    container = Mock()

    container.read_item.return_value = {"count" : 10}
    container.replace_item.side_effect = lambda item_id, item: item

    result = increment_visitor_count(container)
    assert result == 11

    container.read_item.assert_called_once_with(
    "visitor-counter", "visitor-counter"
    )

    container.replace_item.assert_called_once_with(
        "visitor-counter", {"count": 11}
    )