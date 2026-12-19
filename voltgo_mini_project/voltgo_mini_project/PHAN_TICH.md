# PHÂN TÍCH THIẾT KẾ – VOLTGO STATION

## 1. Lựa chọn cấu trúc dữ liệu
| Chức năng | Cấu trúc dữ liệu | Big-O | Lý do chọn | Phương án đã loại |
| :--- | :--- | :--- | :--- | :--- |
| Hàng chờ ưu tiên & thường | `LinkedQueue` | enqueue/dequeue/size: O(1); roi_hang: O(n) | Lấy đầu/thêm cuối O(1), không phải dịch phần tử như list | `list` (`pop(0)` tốn O(n)) |
| Lịch sử Hoàn tác / Làm lại | `LinkedStack` | push/pop/peek/size/clear: O(1) | Cơ chế LIFO tự nhiên cho Undo/Redo | `list` (không đáp ứng C-02 tự cài đặt) |
| Danh sách 5 xe vừa gọi | `collections.deque(maxlen=5)` | append: O(1) | Tự động loại bỏ xe cũ nhất khi vượt quá 5 | `list` (cần cắt mảng thủ công) |
| Lịch sạc trong ngày | `list` | dat_lich: O(n), huy_lich: O(n) | Giữ thứ tự lượt sạc, hỗ trợ chèn/xoá theo `vi_tri` khi Undo/Redo | `LinkedQueue` (không chèn lại đúng vị trí giữa dễ dàng) |

## 2. Độ phức tạp (Big-O) các phương thức chính
- `LinkedQueue.enqueue`, `dequeue`, `peek`, `size`, `is_empty`: O(1)
- `LinkedQueue.roi_hang`: O(n)
- `LinkedStack.push`, `pop`, `peek`, `size`, `clear`, `is_empty`: O(1)
- `TramSac.goi_xe`: O(1)
- `TramSac.xe_den`, `TramSac.roi_hang`: O(n)
- `LichSac.huy_lich`: O(n)
- `bo_phien_xong`: O(n)

## 3. Đo hiệu năng (FR-09)
| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
| :--- | ---: | ---: | ---: |
| 20000 | *(điền số đo máy bạn)* | *(điền số đo)* | *(điền số đo)* |
| 40000 | *(điền số đo máy bạn)* | *(điền số đo)* | *(điền số đo)* |
| 80000 | *(điền số đo máy bạn)* | *(điền số đo)* | *(điền số đo)* |

**Nhận xét khi n gấp đôi:**
- `list.pop(0)` có độ phức tạp O(n) cho mỗi lần lấy, nên lấy hết `n` phần tử tốn O(n²) — khi `n` gấp đôi, thời gian tăng xấp xỉ 4 lần.
- `LinkedQueue.dequeue()` và `deque.popleft()` đều là O(1), nên lấy hết `n` phần tử tốn O(n) — khi `n` gấp đôi, thời gian tăng xấp xỉ 2 lần (`deque` nhanh hơn do cài bằng C).

## 4. Phản biện 3 hàm `ai_*` (FR-11)
| Hàm | Quyết định | Phân tích |
| :--- | :--- | :--- |
| `ai_tong_kwh(ds_phien)` | **Giữ** | Cộng dồn `phien["kwh"]`, O(n) thời gian, O(1) bộ nhớ phụ, đúng cả khi danh sách rỗng (`0`). |
| `ai_bo_phien_xong(ds_phien)` | **Sửa** | Gọi `remove()` khi đang duyệt list làm bỏ sót phần tử kế tiếp; sửa trực tiếp `ds_phien`; tốn O(n²). Đã sửa bằng `bo_phien_xong` dùng list comprehension, O(n), không sửa đầu vào. |
| `ai_dem_luot(ds_bien_so)` | **Sửa / Tối ưu** | Kết quả đúng nhưng chạy O(n²) do dựng list tạm và gọi `count()` trong vòng lặp. |
