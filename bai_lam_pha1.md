# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Phạm Gia Huy
- **Lớp:** CNTT4
- **Link repository:**
- **Hệ điều hành (Windows/macOS):**Laptop Lenovo LOQ, Windows
- **Phiên bản Python (gõ `python --version`):** Python 3.10+

## 4.1. Phân tích độ phức tạp


| Hàm         | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                                                                                                                           |
| ------------ | --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| tim_don_giat | O(n)                                    | vòng lặp for i in range(len(ds)) duyệt qua từng đơn gặt kiểm tra xem đã có đơn nào hay chưa                                                                                                   |
| loc_trung    | O(n^2)                                  | hai vòng lặp trùng nhau lọc vị trí từng đơn gặt và so sánh từng đơn xem có đơn giặt nào trùng nhau hay số bước làm nhiều hơn O(n^2) lần                                          |
| goi_het      | O(n)                                    | vòng lặp   for yc in ds duyệt toàn bộ yêu cầu trong danh sách nếu trạng thái yêu cầu không completed thì đưa về trạng thái chưa thực hiện nếu còn lại thì được phép gói hết |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X]  enqueue
- [X]  dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [ ]  size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [ ]  huy_nhan
- [ ]  hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [ ]  hoan_tac đẩy thao tác vào _lam_lai
- [ ]  lam_lai
- [ ]  dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
(Ghi mã đã thử vào đây – xoá dòng này)

```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
