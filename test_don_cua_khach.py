from don_cua_khach import orders_of


def test_empty_orders():
    assert orders_of([], "KH01") == []


def test_customer_not_found():
    orders = [("KH01", "GH10021"), ("KH03", "GH10047"), ("KH05", "GH10113")]
    assert orders_of(orders, "KH00") == []
    assert orders_of(orders, "KH04") == []
    assert orders_of(orders, "KH99") == []


def test_customer_multiple_orders_in_middle():
    orders = [("KH01", "GH10021"), ("KH03", "GH10047"), ("KH03", "GH10052"), ("KH03", "GH10088"),
              ("KH05", "GH10113"), ("KH07", "GH10160"), ("KH07", "GH10194")]
    assert orders_of(orders, "KH01") == ["GH10021"]
    assert orders_of(orders, "KH03") == ["GH10047", "GH10052", "GH10088"]


def test_customer_multiple_orders_at_end():
    orders = [("KH01", "GH10021"), ("KH03", "GH10047"), ("KH03", "GH10052"), ("KH03", "GH10088"),
              ("KH05", "GH10113"), ("KH07", "GH10160"), ("KH07", "GH10194")]
    assert orders_of(orders, "KH07") == ["GH10160", "GH10194"]
