# Phân tích và thiết kế: bảng xếp hạng sản phẩm bán chạy

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `top_k_v1(sales, k)` | sales list , k int | danh sách top 3 sản phẩm được sắp xếp từ đầu đến cuối với giá trị vào trước sếp trước vào sold lớn hơn sếp trc |Báo lỗi index error nếu k lớn hơn số sản phẩm , sales rồng trả về Gian hàng chưa bán sản phẩm nào , nneeus k<= 0 top_k trả về [] thì só sản phẩm cần xếp hạng phải > 0  |
| `top_k_v2(sales, k)` |sales list , k int | list[tuple[str,int]] gồm k phần tử và giảm dần theo sold ,và nếu số sản phẩm bằng nhau thì vào sales trước sẽ đứng trước | |
| `top_message(sales, k)` |sales list , k int| theo mẫu top k bán chạy sp03(120),.,,|Báo lỗi index error nếu k lớn hơn số sản phẩm , sales rồng trả về Gian hàng chưa bán sản phẩm nào , nneeus k<= 0 top_k trả về [] thì só sản phẩm cần xếp hạng phải > 0  |
| `top_message(sales, k)` |sales list , k int| theo mẫu top k bán chạy sp03(120),.,,|Báo lỗi index error nếu k lớn hơn số sản phẩm , sales rồng trả về Gian hàng chưa bán sản phẩm nào , nneeus k<= 0 top_k trả về [] thì só sản phẩm cần xếp hạng phải > 0  |

## 2. Giải pháp 1

Ý tưởng:

Minh họa trên ví dụ ở mục 1:

Mã giả:

## 3. Giải pháp 2

Ý tưởng:

Minh họa trên ví dụ ở mục 1:

Mã giả:

## 4. Đo thời gian bằng timeit

| n | Giải pháp 1 (giây) | Giải pháp 2 (giây) |
|---|---|---|
| | | |

Phiên bản Python và máy đo:

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | | |
| Bộ nhớ phụ (Big-O) | | |
| Kết quả đo | | |
| Dễ đọc, dễ bảo trì | | |
| Phù hợp với bối cảnh | | |

Giải pháp được chọn và lý do:

## 6. Chạy tay

| Sản phẩm được xét | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| SP01 | | |
