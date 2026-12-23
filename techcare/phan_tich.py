"""Câu 1: Phân tích độ phức tạp thuật toán (KHÔNG SỬA FILE NÀY)."""


def tim_yeu_cau(ds, ma):
    """Tìm vị trí yêu cầu hỗ trợ có mã tương ứng trong danh sách."""
    for i in range(len(ds)):
        if ds[i]["ma"] == ma:
            return i
    return -1


def dem_yeu_cau_trung(ds):
    """Đếm số phần tử trùng nhau trong danh sách bằng cách so sánh các cặp phần tử."""
    dem = 0
    n = len(ds)
    for i in range(n):
        for j in range(i + 1, n):
            if ds[i]["ma"] == ds[j]["ma"]:
                dem += 1
    return dem


def kiem_tra_tat_ca(ds):
    """Kiểm tra tất cả yêu cầu trong danh sách có trạng thái 'completed' hay không."""
    for yc in ds:
        if yc["trang_thai"] != "completed":
            return False
    return True
