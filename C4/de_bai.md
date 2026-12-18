## C4. Phông chữ cho trang tiệm hoa

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: phông web và phông có sẵn trên máy, chọn độ đậm, nhúng Google Fonts bằng thẻ `link`, danh sách phông dự phòng (Lesson 04)

**Bối cảnh.** Tiệm hoa Mười Giờ đã có trang với màu sắc đúng ý. Chủ tiệm chọn phông theo bộ nhận diện của tiệm: tên tiệm và tiêu đề dùng Playfair Display, chữ thân bài dùng Nunito. Khách xem trên máy nào cũng phải thấy đúng hai phông này, kể cả chữ có dấu tiếng Việt; khi mất mạng trang vẫn đọc được.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C4, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C4, 1280 px](mau/mau_1280.png)

**Yêu cầu.**

- Nhúng Google Fonts bằng thẻ `link` trong `head` (kèm hai dòng kết nối trước), đặt trước dòng nối `css/style.css`. Chỉ nhúng kiểu chữ trang dùng: Playfair Display độ đậm 700; Nunito độ đậm 400 và 700.
- Sửa hai khai báo `font-family` trong `css/style.css`: tiêu đề `h1`, `h2` là Playfair Display, dự phòng Georgia rồi họ chung có chân; thân trang là Nunito, dự phòng Arial rồi họ chung không chân.

Tệp phát: `C4.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Hai tệp đã sửa. Kiểm ở mục Rendered Fonts (F12, thẻ Elements, chọn phần tử, ngăn Computed):

| Phần tử | Rendered Fonts |
|---|---|
| `h1` "Tiệm hoa Mười Giờ" | Playfair Display, đủ mọi ký tự |
| Dòng giá "180.000 đồng" | Nunito |

**Tự kiểm.** Trong thư mục `C4`, chạy `python kiem_tra.py` (macOS, Linux: `python3 kiem_tra.py`).
