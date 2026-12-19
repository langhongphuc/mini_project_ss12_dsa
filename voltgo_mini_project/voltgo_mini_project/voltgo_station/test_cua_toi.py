"""Phần 1 (AI-0): bộ test tự viết cho FR-01, FR-02, FR-03."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_ngoai_le():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    try:
        q.dequeue()
        assert False, "Phải báo IndexError khi dequeue rỗng"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"
    try:
        q.peek()
        assert False, "Phải báo IndexError khi peek rỗng"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"


def test_queue_mot_phan_tu_va_them_lai():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.head.value == "A"
    assert q.tail.value == "A"
    assert q.dequeue() == "A"
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0
    q.enqueue("B")
    assert q.head.value == "B"
    assert q.tail.value == "B"
    assert q.to_list() == ["B"]


def test_queue_roi_hang_cac_vi_tri():
    q = LinkedQueue()
    assert q.roi_hang("X") is False

    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.head is None and q.tail is None and q.size() == 0

    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.head.value == "B" and q.size() == 3
    assert q.roi_hang("C") is True
    assert q.to_list() == ["B", "D"] and q.size() == 2
    assert q.roi_hang("D") is True
    assert q.tail.value == "B" and q.size() == 1
    assert q.roi_hang("Z") is False
    q.enqueue("E")
    assert q.to_list() == ["B", "E"] and q.tail.value == "E"


def test_stack_co_ban_va_rong():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0
    try:
        s.pop()
        assert False, "Phải báo IndexError khi pop rỗng"
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"
    try:
        s.peek()
        assert False, "Phải báo IndexError khi peek rỗng"
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"

    s.push(1)
    s.push(2)
    assert s.peek() == 2
    assert s.pop() == 2
    assert s.size() == 1
    s.clear()
    assert s.is_empty() is True and s.head is None


def test_lich_sac_dat_huy_trung():
    ls = LichSac()
    ls.dat_lich("51K-111.11")
    ls.dat_lich("51K-222.22")
    try:
        ls.dat_lich("51K-111.11")
        assert False, "Phải báo ValueError khi trùng lịch"
    except ValueError as e:
        assert str(e) == "Xe đã có lịch sạc"
    assert ls.huy_lich("51K-999.99") is False
    assert ls.huy_lich("51K-111.11") is True
    assert ls.ds_lich == ["51K-222.22"]


def test_lich_sac_hoan_tac_lam_lai_va_xoa_nhanh():
    ls = LichSac()
    assert ls.hoan_tac() is None
    assert ls.lam_lai() is None

    ls.dat_lich("51K-111.11")
    ls.dat_lich("51K-222.22")
    ls.huy_lich("51K-111.11")
    assert ls.ds_lich == ["51K-222.22"]

    assert ls.hoan_tac() == "51K-111.11"
    assert ls.ds_lich == ["51K-111.11", "51K-222.22"]

    assert ls.lam_lai() == "51K-111.11"
    assert ls.ds_lich == ["51K-222.22"]

    assert ls.hoan_tac() == "51K-111.11"
    ls.dat_lich("51K-333.33")
    assert ls.lam_lai() is None
    assert ls.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]
