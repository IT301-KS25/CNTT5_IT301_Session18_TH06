# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách ưu tiên | không | các dòng theo thứ tự ưu tiên | Danh sách chờ đang trống |
| 2. Thêm hành khách chờ | mã, tên, hạng, điểm, giờ (đều nhập dạng str; điểm đổi sang int) | Đã thêm <mã> | lỗi mã, trùng mã, tên, hạng, điểm, giờ (kiểm tra theo thứ tự này) |
| 3. Cấp ghế | số ghế k (str, đổi sang int) | danh sách được cấp; Còn <n> hành khách chờ | Danh sách chờ đang trống; Số ghế phải từ 1 đến <n> |
| 4. Thoát | không | kết thúc chương trình | không |

| Bẫy | Cách xử lý |
|---|---|
| 1. Hạng thẻ là chữ | tra số thứ tự trong TIER_RANK |
| 2. Bằng nhau nhiều tầng | so tiếp điểm, giờ, mã |
| 3. Tiêu chí tăng dần | không dùng reverse=True, chỉ đổi dấu điểm |
| 4. Cấp ghế | kiểm tra danh sách trống và số ghế trước khi xóa; giữ thứ tự đăng ký |
| 5. 30.000 hành khách | một lần sorted; lọc người được cấp bằng set |

## 2. Luồng chương trình

1. waitlist = make_waitlist().
2. Lặp: in menu, đọc lựa chọn.
3. 1: in priority_list(waitlist). 2: đọc 5 dữ liệu, gọi add_passenger. 3: đọc số ghế, gọi upgrade. 4: thoát.
4. Gặp ValueError thì in "Lỗi: ..." rồi quay lại menu.

upgrade: kiểm tra trống, kiểm tra k, lấy k người đầu của priority_list, lưu mã vào set, giữ lại trong waitlist những người không có trong set.

## 3. Khóa tuple, chạy tay

Khóa: (TIER_RANK[hạng], -điểm, giờ, mã).

Python so phần thứ nhất trước. Chỉ khi bằng nhau mới so phần tiếp theo. Giờ dạng HH:MM đủ 2 chữ số nên so chuỗi đúng thứ tự thời gian.

| Hành khách (theo thứ tự đăng ký) | Khóa | Thứ tự |
|---|---|---|
| VN1001 An | (3, -52000, "06:40", "VN1001") | 6 |
| VN1002 Bình | (1, -88000, "06:55", "VN1002") | 4 |
| VN1003 Chi | (0, -150000, "07:20", "VN1003") | 1 |
| VN1004 Dũng | (1, -88000, "06:30", "VN1004") | 3 |
| VN1005 Giang | (2, -61000, "06:10", "VN1005") | 5 |
| VN1006 Hà | (4, 0, "06:05", "VN1006") | 7 |
| VN1007 Khánh | (1, -120000, "07:05", "VN1007") | 2 |

Kết quả: VN1003, VN1007, VN1004, VN1002, VN1005, VN1001, VN1006.

## 4. Hai cách làm sai và kết quả sai

**So tên hạng như chuỗi**, khóa (tên hạng, -điểm, giờ, mã):

VN1001 (Bạc), VN1003 (Bạch kim), VN1006 (Thường), VN1005 (Titan), VN1007, VN1004, VN1002 (Vàng).

Hạng Bạc đứng trên Bạch kim, Thường đứng trên Titan và Vàng.

**Khóa (tên hạng, điểm, giờ) kèm reverse=True:**

VN1007, VN1002, VN1004 (Vàng), VN1005 (Titan), VN1006 (Thường), VN1003 (Bạch kim), VN1001 (Bạc).

Bạch kim bị xếp gần cuối. VN1002 (06:55) đứng trước VN1004 (06:30) vì giờ cũng bị đảo.

## 5. Big-O

- priority_list: tạo n khóa O(n), sắp xếp O(n log n). Tổng O(n log n), bộ nhớ thêm O(n).
- upgrade: priority_list O(n log n), tạo set O(k), lọc O(n). Tổng O(n log n).
- Tra TIER_RANK là O(1) trung bình: dict dùng bảng băm, tính hash của tên hạng rồi tới thẳng vị trí, không phải duyệt lần lượt.