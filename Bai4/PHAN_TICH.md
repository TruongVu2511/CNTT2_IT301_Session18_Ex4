# Phân tích và thiết kế: thứ tự lên máy bay Vietjet
## 1. Input / Output
| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem thứ tự lên máy bay | Không có | Danh sách khách theo thứ tự ưu tiên | Không còn khách chờ |
| Check-in | Mã vé, nhóm, ghế (chuỗi) | Đã check-in VJ1007 | Mã vé sai, mã vé trùng, nhóm sai, ghế sai hoặc ghế đã có người |
| Mời khách lên máy bay | Số khách k (chuỗi) | Mời lên máy bay: VJ1004, VJ1002 | Số khách phải từ 1 đến n |
| Thoát | Không có | Còn n khách chờ. Tạm biệt! | Không có |

### Các trường hợp đặc biệt
- Mã vé viết thường được chuyển thành chữ hoa, ví dụ `vj1007` thành `VJ1007`.
- Nhóm không phân biệt chữ hoa, chữ thường và được lưu theo tên chuẩn.
- Ghế viết thường được chuyển thành chữ hoa, ví dụ `25d` thành `25D`.
- Không cho phép hai hành khách có cùng mã vé hoặc cùng ghế.
- Khi mời khách, phải xóa khách đó khỏi danh sách chờ.
- Khi xem thứ tự, danh sách check-in ban đầu không bị thay đổi.
- Nếu nhập sai dữ liệu, chương trình in lỗi và tiếp tục hiện menu.

## 2. Luồng chương trình
### Chức năng 1: Xem thứ tự lên máy bay
1. Nhận danh sách hành khách hiện tại.
2. Tạo một bản chép của danh sách.
3. Dùng Insertion sort để xếp theo ba tiêu chí.
4. In danh sách đã xếp.
5. Không thay đổi danh sách check-in ban đầu.

### Chức năng 2: Check-in
1. Nhập mã vé, nhóm và ghế.
2. Chuyển mã vé thành chữ hoa.
3. Kiểm tra mã vé có dạng VJ và 4 chữ số.
4. Kiểm tra mã vé đã tồn tại chưa.
5. Kiểm tra nhóm hành khách.
6. Kiểm tra ghế có hợp lệ không.
7. Kiểm tra ghế đã có người chưa.
8. Nếu hợp lệ, thêm hành khách vào cuối danh sách.

### Chức năng 3: Mời khách lên máy bay
1. Nhập số khách cần mời k.
2. Kiểm tra k nằm trong khoảng từ 1 đến số khách đang chờ.
3. Xếp danh sách theo thứ tự lên máy bay.
4. Lấy k khách đầu danh sách.
5. Xóa những khách vừa được mời khỏi danh sách chờ.
6. In mã vé của những khách được mời.

### Chức năng 4: Thoát
1. Đếm số khách còn trong danh sách chờ.
2. In số khách còn lại.
3. Kết thúc chương trình.

## 3. Khóa so sánh ba tiêu chí
Thứ tự lên máy bay dựa trên ba tiêu chí:
1. Nhóm: Hỗ trợ đặc biệt trước, SkyBoss thứ hai, Thường cuối cùng.
2. Hàng ghế: Hàng lớn hơn được lên trước.
3. Chữ ghế: Chữ nhỏ hơn được lên trước.
Ta sử dụng khóa so sánh:
`(group_rank, -row, letter)`
Trong đó:
- `group_rank`: Hỗ trợ đặc biệt = 0, SkyBoss = 1, Thường = 2.
- `row`: Số hàng ghế. Dùng dấu âm để hàng lớn hơn có giá trị nhỏ hơn.
- `letter`: Chữ ghế A đến F, so sánh tăng dần.
Ví dụ:
- Khách Thường ghế 31A có khóa `(2, -31, A)`.
- Khách Thường ghế 31F có khóa `(2, -31, F)`.
Vì A đứng trước F nên ghế 31A được lên trước 31F.
Khóa này giúp so sánh cả ba tiêu chí theo đúng thứ tự ưu tiên.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay
### 4.1. Các bước của giải thuật
1. Tạo bản chép của danh sách hành khách.
2. Bắt đầu từ phần tử thứ hai.
3. Lấy phần tử hiện tại làm `key`.
4. So sánh `key` với các phần tử đứng trước.
5. Nếu phần tử đứng trước có khóa lớn hơn `key`, dịch phần tử đó sang phải.
6. Chèn `key` vào vị trí phù hợp.
7. Lặp lại cho đến hết danh sách.
8. Trả về danh sách mới đã xếp.

### 4.2. Lưu đồ dạng chữ
Bắt đầu

↓

Tạo bản chép danh sách hành khách

↓

Đặt i = 1

↓

i còn nhỏ hơn độ dài danh sách?

- Không: Trả về danh sách đã xếp và kết thúc.
- Có: Lấy phần tử thứ i làm key.

↓

So sánh key với phần tử đứng trước

↓

Khóa phần tử đứng trước lớn hơn khóa key?

- Có: Dịch phần tử đứng trước sang phải, giảm j và tiếp tục so sánh.
- Không: Chèn key vào vị trí j + 1.

↓

Tăng i lên 1

↓

Quay lại kiểm tra i

### 4.3. Chạy tay trên 6 khách mẫu
Danh sách ban đầu:
`[VJ1001, VJ1002, VJ1003, VJ1004, VJ1005, VJ1006]`
**Bước 1: Chèn VJ1002**
VJ1002 thuộc nhóm SkyBoss, ưu tiên hơn VJ1001 thuộc nhóm Thường.
Kết quả:
`[VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006]`

**Bước 2: Chèn VJ1003**
VJ1003 thuộc nhóm Thường, ghế 31F. Hàng 31 lớn hơn hàng 12 của VJ1001 nên VJ1003 đứng trước VJ1001.
Kết quả:
`[VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006]`

**Bước 3: Chèn VJ1004**
VJ1004 thuộc nhóm Hỗ trợ đặc biệt nên đứng trước tất cả khách còn lại.
Kết quả:
`[VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006]`

**Bước 4: Chèn VJ1005**
VJ1005 thuộc nhóm Thường, ghế 31A. Cùng hàng 31 với VJ1003 nhưng chữ A đứng trước F.
Kết quả:
`[VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006]`

**Bước 5: Chèn VJ1006**
VJ1006 thuộc nhóm SkyBoss, ghế 1C. Cùng nhóm SkyBoss với VJ1002 nhưng hàng 2 của VJ1002 lớn hơn hàng 1 của VJ1006 nên VJ1002 đứng trước.
Kết quả cuối cùng:
`[VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]`

### 4.4. Kết quả thứ tự lên máy bay
1. VJ1004 | Hỗ trợ đặc biệt | ghế 18B
2. VJ1002 | SkyBoss | ghế 2A
3. VJ1006 | SkyBoss | ghế 1C
4. VJ1005 | Thường | ghế 31A
5. VJ1003 | Thường | ghế 31F
6. VJ1001 | Thường | ghế 12C

