# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Phạm Gia Huy
- **Lớp:** CNTT4
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**https://share.gemini.google/wwBu7jiEAJDc

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [X]  roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.
>
>
> from cleanpro.hang_doi import LinkedQueue
>
> def test_roi_hang_head_tail_and_single():
> q = LinkedQueue()
> q.enqueue("DH01")
> assert q.roi_hang("DH01") is True
> assert q.head is None
> assert q.tail is None
> assert q._size == 0
>
> q.enqueue("DH02")
> q.enqueue("DH03")
> q.enqueue("DH04")
> assert q.roi_hang("DH02") is True
> assert q.head.value == "DH03"
> assert q.roi_hang("DH04") is True
> assert q.tail.value == "DH03"
> assert q._size == 1
>
> q.enqueue("DH05")
> assert q.dequeue() == "DH03"
> assert q.dequeue() == "DH05"
> def test_roi_hang_missing_and_empty_keeps_order():
> q = LinkedQueue()
> assert q.roi_hang("NONE") is False
> assert q._size == 0
>
> q.enqueue("DH10")
> q.enqueue("DH20")
> q.enqueue("DH10")
> assert q.roi_hang("DH99") is False
> assert q.roi_hang("DH10") is True
> assert q.dequeue() == "DH20"
> assert q.dequeue() == "DH10"
>
>
> ### Kết quả chạy python -m pytest -q test_roi_hang.py
>
> ```text
> def roi_hang(self, value) -> bool:
>         prev = None
>         curr = self.head
>
>         while curr is not None:
>             if curr.value == value:
>                 if prev is None:
>                     self.head = curr.next
>                 else:
>                     prev.next = curr.next
>
>                 if curr is self.tail:
>                     self.tail = prev
>
>                 self._size -= 1
>                 if self.head is None:
>                     self.tail = None
>                 return True
>
>             prev = curr
>             curr = curr.next
>
>         return False(Dán kết quả vào đây – xoá dòng này)
>
> ```
> ## 4.8. Kiểm chứng và phân tích
>
> ### a) Kết quả chạy python kiem_chung.py
>
> ```text
> (Dán toàn bộ kết quả vào đây – xoá dòng này)
>
> ```
>
> | Trường hợp                                                        | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
> | -------------------------------------------------------------------- | --------------------------- | ------------------ |
> | TH1. Hàng rỗng                                                     | Chờ đối chiếu output    |                    |
> | TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng       | Chờ đối chiếu output    |                    |
> | TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | Chờ đối chiếu output    |                    |
> | TH4. Mã đơn giặt không có trong hàng                          | Chờ đối chiếu output    |                    |
>
> ### b) Độ phức tạp của roi_hang
>
>
> | Bước                                                              | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                                             |
> | ------------------------------------------------------------------- | ---------------------------- | -------------------------------------------------------------------------------------------------------------- |
> | Tìm node có giá trị value                                       | O(n)                         | Danh sách liên kết đơn phải duyệt tuần tự từ đầu hàng đến khi gặp node khớp hoặc hết hàng. |
> | Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                         | Chỉ cần cập nhật vài con trỏ liên kết,head/tail và giảm _size theo số thao tác cố định.        |
>
> Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?
>
> Không giảm, vẫn là O(n) ở trường hợp xấu nhất vì bước tìm node theo value vẫn phải duyệt tuyến tính. Con trỏ prev chỉ rút ngắn thao tác gỡ node khi đã có sẵn tham chiếu node, không loại bỏ được chi phí tìm kiếm
