# Phân tích và thiết kế: lô thuốc Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1\. Xem lô theo hạn dùng | Không có (chọn 1) | Danh sách MÃ | TÊN |
| 2\. Nhập lô mới | code (str), drug (str), date (str) | Đã nhập lô <MÃ> | Mã rỗng: Lỗi: Mã lô không được để trống; Trùng mã (kể cả chữ thường): Lỗi: Mã lô đã có: <MÃ>; Tên rỗng: Lỗi: Tên thuốc không được để trống; Ngày sai: Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ |
| 3\. Xuất lô hết hạn trước | Không có (chọn 3) | Xuất lô <MÃ> (<TÊN>, hạn <NGÀY>) | Kho trống: Lỗi: Kho trống |
| 4\. Lô đã hết hạn tính đến ngày | today (str dạng YYYY-MM-DD) | Danh sách lô có hạn < today hoặc Không có lô hết hạn | Ngày sai: Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ; Đúng ngày today: chưa tính là hết hạn |
| 5\. Thoát | Không có (chọn 5) | Còn <N> lô trong kho. Tạm biệt! | Nhập sai menu (VD: 7): Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo lots = make_lots().
2. Lặp vô hạn:
   * Gọi show_menu(), đọc choice = input("Chọn chức năng (1-5): ").strip().
   * 1: show_lots(sort_by_expiry(lots)).
   * 2: Đọc mã, tên thuốc, hạn dùng; gọi add_lot(...); nếu hợp lệ in Đã nhập lô <mã>, nếu ValueError in Lỗi: <msg>.
   * 3: Gọi next_to_sell(lots); nếu hợp lệ in Xuất lô ..., nếu ValueError in Lỗi: <msg>.
   * 4: Đọc ngày kiểm tra; gọi expired(lots, today); nếu rỗng in Không có lô hết hạn, ngược lại show_lots(...); nếu ValueError in Lỗi: <msg>.
   * 5: In Còn <len(lots)> lô trong kho. Tạm biệt! và break.
   * Khác: In Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5..

## 3. So sánh ngày dạng chuỗi

Định dạng YYYY-MM-DD có độ dài cố định và xếp từ **đơn vị lớn nhất đến nhỏ nhất** (năm -> tháng -> ngày), khớp với thứ tự từ điển ASCII/Unicode. Do đó so sánh chuỗi cho kết quả đúng với thứ tự thời gian.

Ngược lại, DD/MM/YYYY đặt ngày lên đầu nên so sánh chuỗi bị sai:

* Ví dụ: "01/12/2026" < "15/03/2026" theo thứ tự chuỗi (vì '0' < '1'), nhưng thực tế **01/12/2026** sau **15/03/2026**.

## 4. Insertion sort: giải thuật, lưu đồ, số phép so sánh

* **Giải thuật (trên bản chép result):**

  1. Với i từ 1 đến len(result) - 1:
     * key = result\[i\], j = i - 1.
     * Trong khi j >= 0 và (result\[j\]\[2\], result\[j\]\[0\]) > (key\[2\], key\[0\]):
       * result\[j + 1\] = result\[j\]
       * j -= 1
     * result\[j + 1\] = key
  2. Trả về result.

* **Lưu đồ (mô tả):** \[Bắt đầu\] -> \[Sao chép lots\] -> \[i = 1..n-1?\] --(Không)--> \[Trả về result\] --(Có)--> \[key = result\[i\], j = i - 1\] -> \[j >= 0 và key < result\[j\]?\] --(Có)--> \[Dịch phải, j--\] -> lặp; --(Không)--> \[Gán result\[j+1\] = key, i++\].

* **Số phép so sánh khóa:**

  * **Đã xếp sẵn:** $n - 1$ phép so sánh (mỗi i chỉ kiểm tra điều kiện while thất bại 1 lần).
  * **Gần xếp xong (Bẫy 5, $n = 3001$, 1 phần tử lệch):** $\approx n$ đến $\approx 2n$ phép so sánh (chạy $\ll 1$ giây).
  * **Xếp ngược (trường hợp xấu nhất):** $\frac{n(n - 1)}{2}$ phép so sánh, độ phức tạp $O(n^2)$.
