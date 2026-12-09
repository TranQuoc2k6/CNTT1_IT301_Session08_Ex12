# Phân tích Bài 12 – Bỏ mọi bài của một ca sĩ khỏi danh sách phát Zing MP3
 
Danh sách mẫu (mục 1 của đề), viết tắt HL = Hoàng Lan, MK = Minh Khôi, TA = Thu An:
 
```
head                                                                  tail
 |                                                                     |
ZM001(HL) -> ZM002(HL) -> ZM003(MK) -> ZM004(HL) -> ZM005(TA) -> ZM006(TA) -> None      size = 6
```
 
## 1. Input/Output
 
| Chức năng | Input | Output trường hợp thường | Bẫy |
|---|---|---|---|
| `add_song(code, title, artist)` | 3 `str` | `Đã thêm: ZM001 - Bình minh trên phố - Hoàng Lan`; node mới nối sau `tail`, `size + 1` | Bẫy 1: `" zm002 "`, `" Mưa đêm "`, `" hoàng lan "` → `Đã thêm: ZM002 - Mưa đêm - Hoàng Lan`. Danh sách rỗng: node mới vừa là `head` vừa là `tail`. Bẫy 3: thêm sau khi `tail` đã lùi vẫn nối đúng |
| `count_by_artist(artist)` | `str` | số nguyên: `count_by_artist("Hoàng Lan")` → `3` | Bẫy 1: `" HOÀNG LAN "` cũng → `3`. Ca sĩ không có bài, hoặc danh sách rỗng → `0` |
| `remove_by_artist(artist)` | `str` | `Đã bỏ 3 bài của Hoàng Lan.`; các bài còn lại giữ thứ tự; `size`, `head`, `tail` cập nhật đúng | Bẫy 2: bài liền nhau ở đầu → `head` là ZM003. Bẫy 3: bài ở cuối → `tail` lùi về ZM004. Bẫy 4: bỏ hết → `Đã bỏ 2 bài của Hoàng Lan.`, `head`, `tail` là `None`, `size` là 0. Bẫy 5: không có → `Không có bài nào của Lê Vy.` (danh sách giữ nguyên, kể cả khi rỗng) |
| `to_lines()` | không | list `["1. ZM003 - Đường về nhà - Minh Khôi", ...]` | danh sách rỗng → `["Danh sách phát đang trống."]` |
 
Thông báo luôn dùng tên ca sĩ **đã chuẩn hóa** (`strip()` rồi `title()`).
 
## 2. Giải pháp cho `remove_by_artist`
 
**Khi duyệt cần giữ node nào?** Danh sách liên kết đơn, node không biết node đứng trước nó. Muốn gỡ một node thì phải sửa `next` của node đứng **trước** nó. Vì vậy duyệt bằng **hai con trỏ**:
 
- `previous`: node cuối cùng đã chắc chắn được **giữ lại**.
- `current`: node đang xét, luôn là `previous.next`.
 
**Sau khi gỡ một node, con trỏ duyệt có bước tiếp không?** **Không.** Sau `previous.next = current.next`, node đứng ngay sau `previous` đã là một node *mới* chưa được kiểm tra (có thể cũng là bài của ca sĩ đó). Vì vậy `previous` đứng yên và `current` lấy lại `previous.next`. Chỉ khi **giữ** một node thì cả `previous` và `current` mới tiến một bước. Hai nhánh này loại trừ nhau (`if / else`), mỗi lượt chỉ dời con trỏ đúng một lần. Hai lỗi hay gặp:
- Gỡ xong mà vẫn chạy thêm lệnh tiến như nhánh "giữ": bài liền sau bài vừa bỏ bị bỏ qua, nên còn sót lại (đúng lỗi mô tả ở Bẫy 2).
- Gỡ xong mà dời `previous` sang node vừa gỡ: các lần nối sau đó sẽ gắn vào một node đã bị loại khỏi danh sách.
 
**Các bài ở đầu danh sách xử lý thế nào?** `head` không có node đứng trước, nên không dùng được công thức `previous.next = ...`. Xử lý riêng bằng vòng `while` ở đầu: chừng nào `head` còn là bài của ca sĩ đó thì `head = head.next`. Dùng `while` (không phải `if`) vì có thể nhiều bài liền nhau ở đầu. Sau vòng này, nếu `head` còn tồn tại thì chắc chắn được giữ, nên `previous` bắt đầu từ `head`.
 
**`tail` xác định lại ở đâu?** Ở **cuối** hàm, sau khi duyệt xong: `previous` lúc đó là node được giữ cuối cùng, nên `tail = previous`. Nếu gỡ hết thì `head` là `None` và `tail = None`. Cả hai trường hợp đều đảm bảo `tail.next` là `None`.
 
**`size`:** giảm 1 mỗi lần gỡ một node.
 
## 3. Mã giả
 
```
target = chuẩn hóa(artist)
removed = 0
 
# Bước 1: gỡ các bài ở đầu
trong khi head khác None và ca_sĩ(head) == target:
    head = head.next;  removed += 1;  size -= 1
 
# Bước 2
nếu head là None:
    tail = None
ngược lại:
    # Bước 3: duyệt phần còn lại bằng hai con trỏ
    previous = head
    current = head.next
    trong khi current khác None:
        nếu ca_sĩ(current) == target:
            previous.next = current.next      # gỡ current
            removed += 1;  size -= 1
            current = previous.next           # previous đứng yên
        ngược lại:
            previous = current                # giữ: cả hai tiến một bước
            current = current.next
    # Bước 4
    tail = previous
 
nếu removed == 0: trả "Không có bài nào của <target>."
ngược lại: trả "Đã bỏ <removed> bài của <target>."
```
 
Tên ca sĩ là phần đứng sau dấu `" - "` cuối cùng (`rsplit(" - ", 1)[1]`), nên tên bài có chứa `" - "` cũng không làm sai.
 
## 4. Chạy tay: bỏ các bài của Hoàng Lan trên ví dụ mục 1
 
| Bước | `previous` | `current` | Hành động | Danh sách sau bước | `removed` | `size` |
|---|---|---|---|---|---|---|
| Ban đầu | – | – | `head` = ZM001 | ZM001 → ZM002 → ZM003 → ZM004 → ZM005 → ZM006 | 0 | 6 |
| 1 | – | – | `head` = ZM001 là HL → `head = ZM002` | ZM002 → ZM003 → ZM004 → ZM005 → ZM006 | 1 | 5 |
| 2 | – | – | `head` = ZM002 là HL → `head = ZM003` | ZM003 → ZM004 → ZM005 → ZM006 | 2 | 4 |
| 3 | – | – | `head` = ZM003 là MK → dừng vòng đầu; đặt `previous = ZM003`, `current = ZM004` | không đổi | 2 | 4 |
| 4 | ZM003 | ZM004 | HL → `ZM003.next = ZM005`; `current = ZM003.next = ZM005`; **`previous` đứng yên** | ZM003 → ZM005 → ZM006 | 3 | 3 |
| 5 | ZM003 | ZM005 | TA → giữ; `previous = ZM005`, `current = ZM006` | không đổi | 3 | 3 |
| 6 | ZM005 | ZM006 | TA → giữ; `previous = ZM006`, `current = None` | không đổi | 3 | 3 |
| Kết thúc | ZM006 | None | `tail = previous = ZM006` | ZM003 → ZM005 → ZM006 | 3 | 3 |
 
Trả về `Đã bỏ 3 bài của Hoàng Lan.`
 
**Bẫy 3 (bài bị bỏ nằm ở cuối), bỏ Thu An trên danh sách gốc:** vòng đầu không chạy (ZM001 là HL); `previous = ZM001`, `current = ZM002` → giữ, giữ, giữ (đến `previous = ZM004`, `current = ZM005`); ZM005 là TA → `ZM004.next = ZM006`, `current = ZM006`, `previous` đứng yên; ZM006 là TA → `ZM004.next = None`, `current = None`. Kết thúc `tail = ZM004`, đúng yêu cầu. Thêm ZM007 sau đó sẽ nối vào `ZM004.next`.
 
## 5. Chi phí (n là số bài)
 
| Chức năng | Thời gian | Lý do |
|---|---|---|
| `add_song` | **O(1)** | có `tail` nên nối thẳng, không duyệt |
| `count_by_artist` | **O(n)** | duyệt một lượt qua mọi node |
| `remove_by_artist` | **O(n)** | một lượt duyệt, mỗi node được xét đúng một lần, mỗi lần gỡ là một phép gán O(1) |
| `to_lines` | **O(n)** | duyệt một lượt, tạo n dòng |
 
Nếu gọi nhiều lần thao tác "tìm và bỏ **một** bài": mỗi lần phải tìm lại từ `head` nên mất O(n). Bỏ k bài thì tốn **O(k · n)**; trường hợp xấu nhất (gần như mọi bài đều của ca sĩ đó, k xấp xỉ n) là **O(n²)**. Gỡ tất cả trong **một lượt duyệt** chỉ tốn O(n) (đã đo: 200.000 bài, bỏ 100.000 bài mất khoảng 0,03 giây).
 
## 6. Kiểm tra
 
`python loc_ca_si.py` in đúng kịch bản của đề, `pytest -q` đạt 8/8 test. Ngoài ra tôi đã đối chiếu 3.000 ca ngẫu nhiên (danh sách ngẫu nhiên, ca sĩ ngẫu nhiên) với kết quả lọc bằng list thường: đúng thứ tự, `size`, `head`, `tail`, `tail.next`, và thêm bài mới sau khi bỏ vẫn nối đúng.
 