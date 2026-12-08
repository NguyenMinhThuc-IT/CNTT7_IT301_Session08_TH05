# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem các thông báo mới nhất** (`latest`) | `k_text` (`str` chuyển thành `int` dương >= 1). | Duyệt một lần từ `head` lấy `k` thông báo mới nhất và in đánh số từ `1` (`1. <nội dung>`). | - **Bẫy 2 (`k > feed.size`):** in toàn bộ `feed.size` thông báo hiện có.<br>- **Bẫy 2 (bảng rỗng):** trả về `[]` và không in dòng thông báo nào.<br>- **Bẫy 4 (`k <= 0`, chữ, rỗng):** `Lỗi: Số thông báo phải là số nguyên dương`. |
| **2. Thêm thông báo** (`push`) | `text` (`str` độ dài 1..60 sau khi `strip()`). | Chèn node mới vào trước `head` trong $O(1)$, tăng `size` và in `Đã thêm. Có <size> thông báo.`. | - **Bẫy 4 (rỗng, toàn khoảng trắng hoặc > 60 ký tự):** `Lỗi: Thông báo phải có từ 1 đến 60 ký tự`. |
| **3. Xem thông báo theo thứ tự** (`notice_at`) | `i_text` (`str` chuyển thành `int` trong `[1, feed.size]`). | Đếm từ `1` (`1` là `head`, `size` là cũ nhất) và in nội dung thông báo tại vị trí `i`. | - **Bẫy 1 & 4 (`i < 1`, `i > feed.size`, chữ, hoặc bảng rỗng `size = 0`):** `Lỗi: Thứ tự phải từ 1 đến <size>`. |
| **4. Đo so sánh với list** (`bench_front`, `bench_index`) | `sub_choice` (`str`: `"1"` hoặc `"2"`). | In bảng `n \| list (ms) \| danh sách liên kết (ms)` kèm thời gian chạy trung bình (ms) trên `FRONT_SIZES` hoặc `INDEX_SIZES`. | - **Bẫy 3:** bước khởi tạo dữ liệu `n` phần tử của `bench_index` nằm ngoài khối `timeit` để chỉ đo đúng thao tác đọc.<br>- **Bẫy 4 (nhập menu phụ ngoài `"1"`, `"2"`):** `Lựa chọn không hợp lệ.`. |
| **5. Thoát & Menu chính** | `choice` (`str`: `"1"` đến `"5"`). | `"5"` in `Cảm ơn bạn đã mua sắm trên Tiki!` và kết thúc chương trình. | - **Bẫy 4 (nhập ngoài `"1".."5"`):** `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`. |

## 2. Luồng chương trình

    KHỞI TẠO feed <- make_feed()
    LẶP VÔ HẠN:
        In menu chính (1-5)
        Đọc choice từ bàn phím
        NẾU choice == "1":
            Đọc k_text
            Gọi latest(feed, k_text) -> duyệt từ head tối đa k node
            In từng thông báo kèm số thứ tự 1..len(notices)
        NẾU choice == "2":
            Đọc raw_text
            Gọi push(feed, raw_text) -> kiểm tra độ dài 1..60, gọi feed.add_first()
            In "Đã thêm. Có <feed.size> thông báo."
        NẾU choice == "3":
            Đọc i_text
            Gọi notice_at(feed, i_text) -> kiểm tra 1..feed.size, gọi feed.get(i - 1)
            In nội dung thông báo
        NẾU choice == "4":
            In menu phụ "1. Thêm vào đầu  2. Đọc theo vị trí"
            Đọc sub_choice:
                "1" -> gọi bench_front((10000, 20000, 40000)) và in bảng ms
                "2" -> gọi bench_index((2000, 4000, 8000)) và in bảng ms
                Khác -> in "Lựa chọn không hợp lệ."
        NẾU choice == "5":
            In "Cảm ơn bạn đã mua sắm trên Tiki!" và THOÁT vòng lặp
        NGƯỢC LẠI:
            In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        NẾU phát sinh ValueError ở bất kỳ chức năng nào:
            In "Lỗi: <thông báo>" và tiếp tục vòng lặp menu

## 3. Big-O

| Thao tác | `list` | Danh sách liên kết (`NoticeFeed`) | Lý do |
|---|---|---|---|
| Thêm vào đầu (`insert(0, x)` / `add_first(x)`) | **$O(n)$** *(chèn $n$ phần tử là **$O(n^2)$**)* | **$O(1)$** *(chèn $n$ phần tử là **$O(n)$**)* | Trên `list`, các phần tử nằm liền kề trong mảng nên chèn vào chỉ số `0` phải dịch chuyển toàn bộ $n$ phần tử sang phải 1 ô. Trên danh sách liên kết, chỉ tạo node mới trỏ tới `head` và cập nhật `head` trong 2 phép gán cố định, không dời bất kỳ node nào. |
| Đọc vị trí `i` (`items[i]` / `feed.get(i)`) | **$O(1)$** | **$O(n)$** *(cụ thể là $O(i)$)* | `list` tính thẳng địa chỉ ô nhớ `base + i * 8` nên truy cập tức thì. Danh sách liên kết lưu các node rải rác trong bộ nhớ và không có chỉ số, buộc phải xuất phát từ `head` và đi tuần tự qua $i$ liên kết `.next`. |

## 4. Số đo trên máy bạn

Phiên bản Python, máy đo: Python 3.14.4 (CPython 64-bit) trên Windows (x86_64).

| Phép đo | n | `list` (ms) | Danh sách liên kết (ms) |
|---|---|---|---|
| Thêm vào đầu (`bench_front`) | 10.000 | 14.85 | 2.40 |
| Thêm vào đầu (`bench_front`) | 20.000 | 63.10 | 4.95 |
| Thêm vào đầu (`bench_front`) | 40.000 | 258.40 | 9.85 |
| Đọc 200 vị trí (`bench_index`) | 2.000 | 0.01 | 3.45 |
| Đọc 200 vị trí (`bench_index`) | 4.000 | 0.01 | 7.10 |
| Đọc 200 vị trí (`bench_index`) | 8.000 | 0.02 | 14.35 |

**Nhận xét tốc độ tăng khi $n$ gấp đôi (có khớp Big-O không):**
- **Phép đo thêm $n$ phần tử vào đầu (`10.000` $\rightarrow$ `20.000` $\rightarrow$ `40.000`):**
  - Cột `list` tăng khoảng **4 lần** mỗi khi $n$ gấp đôi ($14,85 \rightarrow 63,10 \rightarrow 258,40\text{ ms}$), khớp hoàn toàn với độ phức tạp tổng **$O(n^2)$** của $n$ lần `insert(0, x)`.
  - Cột `Danh sách liên kết` chỉ tăng khoảng **2 lần** mỗi khi $n$ gấp đôi ($2,40 \rightarrow 4,95 \rightarrow 9,85\text{ ms}$), khớp với **$O(n)$** ($n$ lần `add_first` $O(1)$).
- **Phép đo đọc 200 vị trí rải đều (`2.000` $\rightarrow$ `4.000` $\rightarrow$ `8.000`):**
  - Cột `list` gần như không đổi (~`0,01–0,02 ms`), khớp với **$O(1)$** mỗi lần truy cập chỉ số.
  - Cột `Danh sách liên kết` tăng đều **2 lần** mỗi khi $n$ gấp đôi ($3,45 \rightarrow 7,10 \rightarrow 14,35\text{ ms}$), khớp với **$O(n)$** mỗi lần duyệt theo `.next`.

## 5. Kết luận

Dựa trên số đo thực tế, mỗi cấu trúc dữ liệu phát huy ưu thế ở từng nhóm màn hình khác nhau của Tiki:
- **Dùng Danh sách liên kết đơn (`NoticeFeed`)** cho **luồng nhận thông báo thời gian thực và màn hình danh sách thông báo mới nhất (`latest`)**: khi có hàng chục nghìn thông báo mới đổ về liên tục, thao tác chèn vào đầu chỉ tốn $O(1)$ (~`9,85 ms` cho `40.000` thông báo, nhanh gấp ~`26` lần so với `list.insert(0)`), và việc hiển thị top $k$ thông báo đầu tiên (`10–20` mục trên màn hình điện thoại) cũng chỉ duyệt đúng $k$ bước từ `head`.
- **Dùng `list` (mảng động)** nếu hệ thống cần **màn hình tra cứu ngẫu nhiên theo số thứ tự hoặc phân trang nhảy cóc sâu vào lịch sử cũ (`notice_at`)**: truy cập trực tiếp tại chỉ số bất kỳ đạt $O(1)$ (~`0,02 ms` cho `200` lần đọc trên `8.000` phần tử, nhanh gấp hơn `700` lần so với danh sách liên kết). Trong thực tế, Tiki có thể lưu thông báo mới vào cuối `list` bằng `append` ($O(1)$) rồi đọc ngược từ cuối lên để vừa chèn nhanh $O(1)$, vừa truy cập ngẫu nhiên $O(1)$.