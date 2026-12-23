"""Câu 5: Bài toán đệ quy và sửa lỗi hàm kiểm tra chuỗi đối xứng.

KHÔNG dùng vòng lặp for/while, list comprehension, map(), reduce(), sum().
"""


def tong_chi_phi(ds_chi_phi):
    # HOAN_THIEN (Câu 5a)
    pass


def la_doi_xung(ma):
    """Kiểm tra mã yêu cầu đọc xuôi và đọc ngược giống nhau."""
    # SUA_LOI (Câu 5b: chỉ sửa phần trường hợp cơ sở, giữ cách làm đệ quy)
    if len(ma) == 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
