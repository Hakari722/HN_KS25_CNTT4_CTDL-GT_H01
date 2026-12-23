"""Câu 8a: Kiểm chứng 4 trường hợp biên của huy_yeu_cau (KHÔNG SỬA FILE NÀY)."""
from hang_doi import LinkedQueue


def in_trang_thai(q):
    return (
        f"to_list() = {q.to_list()}; size() = {q.size()}; "
        f"head is None: {q.head is None}; tail is None: {q.tail is None}"
    )


def chay():
    print("TH1. Hàng đợi rỗng, gọi huy_yeu_cau('TC001')")
    q1 = LinkedQueue()
    kq1 = q1.huy_yeu_cau("TC001")
    print(f"   huy_yeu_cau trả {kq1}; {in_trang_thai(q1)}")

    print("TH2. Hàng đợi chỉ có TC001, hủy TC001")
    q2 = LinkedQueue()
    q2.enqueue("TC001")
    kq2 = q2.huy_yeu_cau("TC001")
    print(f"   huy_yeu_cau trả {kq2}; {in_trang_thai(q2)}")

    print("TH3. Hàng TC001, TC002, TC003; hủy phần tử cuối rồi thêm TC004")
    q3 = LinkedQueue()
    for ma in ("TC001", "TC002", "TC003"):
        q3.enqueue(ma)
    kq3 = q3.huy_yeu_cau("TC003")
    print(f"   huy_yeu_cau trả {kq3}; {in_trang_thai(q3)}")
    q3.enqueue("TC004")
    print(f"   Sau khi thêm TC004: {in_trang_thai(q3)}")

    print("TH4. Hàng TC001, TC002; gọi huy_yeu_cau('TC999') (không có trong hàng)")
    q4 = LinkedQueue()
    q4.enqueue("TC001")
    q4.enqueue("TC002")
    kq4 = q4.huy_yeu_cau("TC999")
    print(f"   huy_yeu_cau trả {kq4}; {in_trang_thai(q4)}")


if __name__ == "__main__":
    chay()
