# NHẬT KÝ SỬ DỤNG AI

## 1. Link hội thoại với AI
- Hội thoại: *(dán link chia sẻ cuộc trò chuyện này)*

## 2. Bảng Giữ – Sửa – Loại bỏ cho 3 hàm `ai_*`
| Hàm | Quyết định (Giữ / Sửa / Loại bỏ) | Lý do | Dữ liệu thử |
| :--- | :--- | :--- | :--- |
| `ai_tong_kwh` | Giữ | Đúng yêu cầu, O(n) thời gian, O(1) bộ nhớ phụ | `[{"kwh": 10}, {"kwh": 25}]` -> `35`; `[]` -> `0` |
| `ai_bo_phien_xong` | Sửa | Xoá phần tử khi đang duyệt làm sót phần tử; biến đổi list gốc; O(n²) | `[{"bien_so": "A", "trang_thai": "xong"}, {"bien_so": "B", "trang_thai": "xong"}, {"bien_so": "C", "trang_thai": "dang_sac"}]` |
| `ai_dem_luot` | Sửa / Tối ưu | Đúng kết quả nhưng O(n²) do dựng list tạm và gọi `count()` lặp lại | `["51K-111.11", "30A-222.22", "51K-111.11"]` -> `[("51K-111.11", 2), ("30A-222.22", 1)]` |

## 3. Kiểm chứng trường hợp biên / Lỗi phát hiện
- Đã kiểm tra `LinkedQueue.roi_hang` ở 4 vị trí: node đầu, node giữa, node cuối, node duy nhất để đảm bảo `head`, `tail`, `_size` luôn đồng bộ.
- Đã kiểm tra `LichSac.hoan_tac()` và `lam_lai()` khi thực hiện thao tác mới (`dat_lich`/`huy_lich`) phải gọi `_lam_lai.clear()`.
- Đã kiểm tra `tien_sac(35)` cho đúng `137500` và không dùng vòng lặp/comprehension/`sum`/`map`/`reduce`.
- Đã lưu ý `dinh_dang_tien()` trong `tien_sac.py` đã trả sẵn `"đ"` ở cuối nên `main.py` không nối thêm `"đ"`.
