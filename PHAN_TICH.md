1. Input / Output

| Chức năng | Input | Output thường | Trường hợp bẫy |
|---|---|---|---|
| 1. Ít tờ nhất | số tiền | `Đổi: 3 tờ 500.000đ, 1 tờ 200.000đ, ...` (bỏ mệnh giá 0 tờ), ghi vào lịch sử | Số tiền sai: in lỗi, không ghi lịch sử |
| 2. Số cách đổi | giải pháp 1 hoặc 2, số tiền | `Có 451 cách đổi 500.000đ.` | Giải pháp sai: `Lựa chọn không hợp lệ.`; số tiền sai: in lỗi; 10.000đ có 1 cách, 20.000đ có 2 cách |
| 3. Lịch sử | không | danh sách các lượt đổi | Chưa có: `Chưa có lượt đổi nào.` |
| 4. Đo | không | bảng thời gian 500.000đ, 1.000.000đ, 1.500.000đ | không |
| 5. Thoát | không | kết thúc chương trình | không |

Số tiền sai (chữ, số lẻ, không phải bội của 10.000đ, ngoài 10.000đ đến 3.000.000đ):
`Lỗi: Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ.`

Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

 2. Luồng chương trình

1. Tạo danh sách lịch sử rỗng.
2. Lặp: in menu, đọc lựa chọn.
3. Chọn 1: đọc số tiền, tính số tờ, in và ghi lịch sử.
4. Chọn 2: hỏi giải pháp, đọc số tiền, đếm số cách, in kết quả.
5. Chọn 3: in lịch sử. Chọn 4: in bảng đo. Chọn 5: thoát.
6. Lỗi ở bước nào cũng chỉ in thông báo rồi quay lại menu.

 3. Phương án ít tờ nhất

Lấy nhiều tờ lớn nhất có thể, phần còn lại đổi tiếp bằng các mệnh giá nhỏ hơn.

```
fewest_notes(amount, denominations):
    nếu hết mệnh giá: trả về rỗng
    count = amount // mệnh giá đầu
    rest = amount % mệnh giá đầu
    trả về (mệnh giá đầu, count) + fewest_notes(rest, các mệnh giá còn lại)
```

Ví dụ 1.780.000đ: 3 tờ 500.000đ, còn 280.000đ; 1 tờ 200.000đ, còn 80.000đ; 1 tờ 50.000đ, 1 tờ 20.000đ, 1 tờ 10.000đ.

 4. Hai giải pháp đếm số cách đổi

 Giải pháp 1: đệ quy

Với mệnh giá đang xét có hai lựa chọn: dùng thêm một tờ (số tiền giảm đi), hoặc bỏ hẳn mệnh giá đó.
Việc chỉ bỏ mệnh giá theo thứ tự cố định giúp 20.000 + 10.000 và 10.000 + 20.000 chỉ tính một cách.

```
count_ways_v1(amount, denominations):
    nếu amount == 0: trả về 1
    nếu amount < 0 hoặc hết mệnh giá: trả về 0
    trả về count_ways_v1(amount - mệnh giá đầu, denominations)
         + count_ways_v1(amount, denominations bỏ mệnh giá đầu)
```

Cây lời gọi với 50.000đ (chỉ vẽ 3 mệnh giá 50.000đ, 20.000đ, 10.000đ, đơn vị nghìn đồng):

```
f(50, [50,20,10])
├── f(0, [50,20,10]) = 1
└── f(50, [20,10])
    ├── f(30, [20,10])
    │   ├── f(10, [20,10])
    │   │   ├── f(-10, [20,10]) = 0
    │   │   └── f(10, [10])          <- lặp lại
    │   │       ├── f(0, [10]) = 1
    │   │       └── f(10, []) = 0
    │   └── f(30, [10])
    │       ├── f(20, [10])
    │       │   ├── f(10, [10])      <- lặp lại
    │       │   └── f(20, []) = 0
    │       └── f(30, []) = 0
    └── f(50, [10]) = 1
```

Kết quả 4 cách: 50; 20+20+10; 20+10+10+10; 10x5.

Vì sao chậm: cùng một bài toán nhỏ (ví dụ `f(10, [10])`) bị tính lại nhiều lần. Số tiền càng lớn thì số lần lặp tăng rất nhanh.

 Giải pháp 2: quy hoạch động

Dùng bảng `ways[t]` là số cách đổi t (tính theo đơn vị 10.000đ). Với mỗi mệnh giá, cập nhật `ways[t] += ways[t - mệnh giá]`. Mỗi ô chỉ tính một lần.

```
count_ways_v2(amount, denominations):
    ways = [1, 0, 0, ..., 0]
    với mỗi mệnh giá:
        với total từ mệnh giá đến amount:
            ways[total] += ways[total - mệnh giá]
    trả về ways[amount]

## 5. Phân tích độ phức tạp

| Thuật toán | Thời gian tệ nhất | Bộ nhớ phụ | Độ sâu đệ quy |
|---|---:|---:|---:|
| `fewest_notes` | \(O(d)\) | \(O(d)\) do ngăn xếp và kết quả; \(d=6\) | 6 |
| `count_ways_v1` | Hàm mũ theo số trạng thái/cây, chưa được bộ nhớ hóa | \(O(d)\) ngăn xếp đệ quy | khoảng \(O(amount/min)\) trên nhánh dùng tờ |
| `count_ways_v2` | \(O(d \times amount/min)\) | \(O(amount/min)\) | 0; không dùng đệ quy |

Trong đó `d` là số mệnh giá, `amount/min` là số đơn vị 10.000đ (tối đa 300).

## 6. Đo trên máy soạn

- Phiên bản Python: xem kết quả `python --version`.
- Phiên bản Python: 3.15.2 (64-bit, Windows).
- Giải pháp 1 đo bằng 3 lần lặp; giải pháp 2 đo bằng 100 lần lặp; mỗi ô là trung bình.

| số tiền | giải pháp 1 (ms) | giải pháp 2 (ms) |
|---|---:|---:|
| 500.000đ | 0.89 | 0.008 |
| 1.000.000đ | 14.00 | 0.018 |
| 1.500.000đ | 103.99 | 0.049 |

## 7. Bảng so sánh 5 tiêu chí

| Tiêu chí | Giải pháp 1: đệ quy không nhớ | Giải pháp 2: quy hoạch động |
|---|---|---|
| Tốc độ | Chậm, đặc biệt ở 1.500.000đ vì tính lại trạng thái | Rất nhanh, dưới 1 giây tại 3.000.000đ |
| Bộ nhớ phụ | Ngăn xếp đệ quy; không có bảng kết quả | Bảng một chiều gồm tối đa 301 ô |
| Độ sâu đệ quy | Tăng theo nhánh dùng tờ và số mệnh giá | Không đệ quy |
| Độ dễ đọc | Trực tiếp mô tả hai lựa chọn | Dễ hiểu nhờ bảng số cách |
| Phù hợp bối cảnh | Phù hợp mô tả bài toán và dữ liệu nhỏ | Phù hợp quầy giao dịch, cần truy vấn nhanh nhiều lần |




