# Phân tích và thiết kế: Vietjet Boarding CLI

## 1. Input / Output

| Chức năng | Input | Output |
|---|---|---|
| Xem thứ tự | Danh sách khách chờ | In số thứ tự, mã vé, nhóm, ghế; nếu rỗng: Không còn khách chờ |
| Check-in | Mã vé, nhóm, ghế | Đã check-in <mã vé>; thêm vào danh sách chờ |
| Mời khách | Số nguyên k từ 1 đến n | Mời lên máy bay: <mã>, <mã>; xóa k khách đầu theo thứ tự ưu tiên |
| Thoát | 4 | Còn <n> khách chờ. Tạm biệt! |

### Kiểm tra dữ liệu

- Mã vé phải có dạng VJ và 4 chữ số: bỏ khoảng trắng hai đầu, viết hoa trước khi kiểm tra.
- Hành khách đã check-in: <mã> nếu mã đã có trong danh sách chờ.
- Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường.
- Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F.
- Ghế <ghế> đã có người nếu ghế đã có trong danh sách chờ.
- Số khách phải từ 1 đến <n> nếu k không phải số nguyên hoặc ngoài phạm vi.
- Các lỗi nghiệp vụ được in sau tiền tố Lỗi:. Không thay đổi danh sách khi dữ liệu sai.
- Nhóm, mã vé, ghế không phân biệt hoa thường. Lưu nhóm theo tên chuẩn, mã vé và chữ ghế viết hoa.
- Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.

## 2. Luồng chương trình

1. Tạo danh sách bằng make_passengers().
2. In menu và đọc lựa chọn.
3. Nếu chọn 1: tạo bản sao danh sách, sắp xếp rồi in kết quả.
4. Nếu chọn 2: nhập mã vé, nhóm, ghế; kiểm tra lần lượt; nếu hợp lệ thì thêm khách.
5. Nếu chọn 3: nhập k; kiểm tra phạm vi; lấy k khách đầu theo thứ tự lên máy bay và xóa khỏi danh sách chờ.
6. Nếu chọn 4: in số khách còn chờ và kết thúc.
7. Nếu có ValueError: in thông báo lỗi rồi quay lại menu.

Các hàm nghiệp vụ chỉ nhận tham số và trả kết quả, không gọi input() hoặc print().

## 3. Khóa so sánh ba tiêu chí

Khóa của mỗi khách là (hạng nhóm, -hàng ghế, chữ ghế).

- Hỗ trợ đặc biệt: 0; SkyBoss: 1; Thường: 2.
- Dùng số hàng âm để hàng lớn đứng trước khi so sánh tăng dần.
- Chữ ghế A đến F so sánh tăng dần.

Ví dụ: khách Thường 31A có khóa (2, -31, A), đứng trước Thường 31F (2, -31, F), và cả hai đứng trước Thường 12C (2, -12, C).

## 4. Insertion sort

### Các bước

1. Sao chép danh sách chờ sang result.
2. Xét từng khách từ vị trí 1 đến hết, lưu khách hiện tại.
3. So sánh với các khách bên trái. Nếu khóa bên trái lớn hơn khóa hiện tại thì dịch sang phải một vị trí.
4. Chèn khách hiện tại vào vị trí trống.
5. Trả về result, không thay đổi danh sách gốc.

### Lưu đồ

```mermaid
flowchart TD
    A[Bắt đầu] --> B[Sao chép danh sách]
    B --> C[i = 1]
    C --> D{i < n?}
    D -- Không --> H[Trả danh sách mới]
    D -- Có --> E[Lưu khách i, j = i - 1]
    E --> F{j >= 0 và khóa bên trái lớn hơn?}
    F -- Có --> G[Dịch khách sang phải, j = j - 1]
    G --> F
    F -- Không --> I[Chèn khách vào j + 1]
    I --> J[i = i + 1]
    J --> D
```

### Chạy tay 6 khách mẫu

Dùng số cuối mã vé để viết ngắn (1001 là VJ1001).

| Lượt | Khách đang chèn | Danh sách sau lượt |
|---|---|---|
| Ban đầu | - | 1001, 1002, 1003, 1004, 1005, 1006 |
| i = 1 | 1002 | 1002, 1001, 1003, 1004, 1005, 1006 |
| i = 2 | 1003 | 1002, 1003, 1001, 1004, 1005, 1006 |
| i = 3 | 1004 | 1004, 1002, 1003, 1001, 1005, 1006 |
| i = 4 | 1005 | 1004, 1002, 1005, 1003, 1001, 1006 |
| i = 5 | 1006 | 1004, 1002, 1006, 1005, 1003, 1001 |

Kết quả: VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001.

### Độ phức tạp

- Tốt nhất: O(n) khi danh sách đã đúng thứ tự.
- Trung bình và xấu nhất: O(n²).
- Bộ nhớ phụ: O(n) do phải sao chép danh sách.

## 5. Kiểm thử

Chạy python kiem_tra.py. Bộ kiểm tra gốc gồm 4 mục: kiểm tra ghế, nhóm và check-in; thứ tự lên máy bay; mời k khách; chạy main.py với chuỗi phím tự động.
