# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Input | Output / Lỗi |
|---|---|---|
| Xem theo giờ | Chọn 1 | Giờ tăng dần, cùng giờ theo mã |
| Xem theo ghế | Chọn 2 | Ghế giảm dần, cùng ghế theo mã |
| Thêm suất | Mã, tên phim, giờ, ghế | Thêm thành công / báo lỗi nếu dữ liệu sai |
| Đặt vé | Mã suất, số vé (1-10) | Trừ ghế / báo lỗi nếu ko đủ ghế |
| Thoát | Chọn 4 | Tạm biệt |

**Các bẫy:**
- Giờ sai: `07:59`, `24:00`, `9:15`, `09:60`... -> báo lỗi giờ.
- Mã trống/trùng -> báo lỗi mã.
- Tên phim trống -> báo lỗi tên phim.
- Ghế ko phải số nguyên hoặc ngoài 0-200 -> báo lỗi ghế.
- Đặt 0, 11 vé hoặc chữ -> báo lỗi số vé.
- Đặt quá số ghế -> báo số ghế còn lại.
- Mã ko tồn tại -> báo ko có suất.
- Menu phụ nhập khác 1, 2 -> báo lựa chọn ko hợp lệ.

## 2. Luồng chương trình (cả menu phụ)

1. Tạo danh sách suất chiếu ban đầu.
2. Hiện menu chính, nhận lựa chọn.
3. Dùng `match case` xử lý:
   - Case 1: Hiện menu phụ, chọn kiểu xếp -> gọi `sort_shows()` -> in danh sách và số lượt.
   - Case 2: Nhập thông tin -> gọi `add_show()` -> báo kết quả.
   - Case 3: Nhập mã và số vé -> gọi `book()` -> cập nhật ghế.
   - Case 4: Thoát chương trình.
   - Case _: Báo lựa chọn sai.
4. Nếu có lỗi thì bắt `ValueError`, in `Lỗi:` rồi quay lại menu.

## 3. Hàm so sánh cho hai cách xếp

Dùng `should_swap(a, b)` để kiểm tra a có cần đứng sau b ko.

- Theo giờ: nếu `a[2] > b[2]` thì đổi chỗ (giờ tăng dần).
- Theo ghế: nếu `a[3] < b[3]` thì đổi chỗ (ghế giảm dần).
- Nếu khóa chính bằng nhau thì so mã: `a[0].upper() > b[0].upper()` thì đổi.

## 4. Bubble sort có cờ

**Các bước:**
1. Tạo bản sao danh sách, ko sửa lịch gốc.
2. Duyệt từng cặp phần tử đứng cạnh nhau.
3. Nếu sai thứ tự thì đổi chỗ và bật cờ `swapped = True`.
4. Hết 1 lượt, nếu cờ vẫn False thì dừng.
5. Trả về danh sách mới và số lượt chạy.

**Lưu đồ:**

```text
       Bắt đầu
          |
    Sao chép list
          |
    swapped = False
          |
    Duyệt các cặp kề nhau
          |
     Cần đổi chỗ?
       /      \
     Có        Không
      |          |
   Đổi chỗ      Bỏ qua
      |          |
 swapped=True   |
       \        /
      Hết lượt?
          |
    swapped = False?
       /       \
     Có         Không
      |           |
     Dừng     Lượt tiếp