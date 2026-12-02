# Tiếng Trung Mỗi Ngày

Công cụ tự học tiếng Trung phổ thông dành cho người Việt bắt đầu từ số 0. Lộ trình 24 tuần × 3 bài = **72 bài**, **631 mục từ/cụm duy nhất**, **672 câu kiểm tra** (432 theo bài, 240 theo tuần). Giao diện tiếng Việt, chữ giản thể, pinyin có dấu thanh. Không gắn với chứng chỉ HSK hoặc bảo đảm thông thạo.

## Mở và học ngay

Nhấp đúp **`index.html`**, hoặc dùng “Open file” trong Chrome/Edge/Firefox/Safari hiện đại. Chỉ cần giữ file này: toàn bộ HTML, CSS, JavaScript và giáo trình đã được nhúng. Không cần Python, Node, npm, tài khoản hay kết nối mạng để học, làm quiz, ôn từ và xuất dữ liệu.

1. Vào **Cài đặt** chọn ngày bắt đầu và 20/45/60 phút mỗi ngày; mặc định 45 phút.
2. **Hôm nay** gợi ý buổi tiếp theo dựa vào tiến độ. Lịch theo ngày bắt đầu chỉ tham khảo; bỏ một ngày không tự nhảy bài.
3. Ôn các từ đến hạn, học bài rồi chọn **Tôi đã học nội dung**.
4. Chọn và xác nhận từng câu kiểm tra, đọc giải thích rồi **Nộp và lưu kết quả**. Cần ít nhất 5/6 đúng để hoàn thành bài. Mỗi câu chỉ được chấm một lần trong lượt; làm lại tạo lượt mới.
5. Tự nói/viết theo hướng dẫn, lưu ghi chú và rubric 0/1/2. Ứng dụng không chấm phát âm hoặc bài tự do tự động.

Nhịp gợi ý một tuần: bài A → ôn A → bài B → ôn A/B → bài C → ôn và kiểm tra tuần; buổi 7 nghỉ/đọc lại. Hai tuần đầu dành khoảng nửa thời gian cho phát âm. Mọi bài đều mở tự do trong **Lộ trình**. Tuần hoàn thành khi đủ ba bài và kiểm tra tuần đạt 8/10.

## Từ vựng và lịch ôn

Tìm chữ Hán, pinyin hoặc nghĩa có/không dấu. Tiếng Việt hỗ trợ đ/Đ; pinyin coi ü, v, u: tương đương, giữ u riêng: `lǜ`, `lv`, `lu:` cùng tìm 绿; `lu` không bị đổi thành `lü`. Có bộ lọc tuần, đã học, đến hạn và khó; đánh dấu khó không tự tăng mức nhớ.

Từ chỉ được đăng ký ôn khi lần đầu hoàn thành bài có từ đó, hạn đầu là đầu ngày mai theo múi giờ thiết bị. Cùng từ dùng một ID toàn khóa. Sau khi lật thẻ:

- **Đã nhớ:** khoảng cách 1, 3, 7, 14, 30 ngày theo mức; từ mức 5 vẫn cách 30 ngày. Hẹn đầu ngày tương ứng, tính từ ngày thực sự ôn.
- **Chưa nhớ:** mức về 0, hẹn lại 10 phút sau.
- Mỗi từ tối đa một lần mỗi lượt; danh sách được chụp khi bắt đầu. Từ quên trở lại ở lượt mới khi đến hạn.
- **Ôn tự do/Ôn thử:** ghi nhận hoạt động học, giữ nguyên lịch và bộ đếm chính thức, không tự đăng ký từ chưa học. Có thể đảo thẻ nghĩa → chữ Hán.

Ngày học/streak dùng ngày địa phương của thiết bị. Nộp bài kiểm tra hoặc đánh giá thẻ sau khi lật mới tính ngày có học; chỉ mở trang không tính. Streak nối đến hôm nay hoặc hôm qua. Nhật ký giữ 5.000 sự kiện mới nhất; khi bị cắt có thông báo thống kê không đầy đủ. Không đo thời gian học bằng thời gian mở tab.

## Lưu, sao lưu và khôi phục

Tiến độ lưu bằng localStorage khi trình duyệt cho phép. Qua `file://`, chế độ riêng tư hoặc cấu hình bảo mật, khả năng lưu có thể khác nhau. Khi bị chặn/hết dung lượng, ứng dụng báo **Tiến độ chỉ được giữ trong phiên này** và vẫn cho xuất JSON. Không coi thông báo thao tác trong phiên là bằng chứng đã ghi được xuống ổ đĩa.

Trong **Cài đặt** chọn **Xuất bản sao JSON** để tải điểm, cài đặt, lịch ôn, hoạt động và ghi chú. Xuất định kỳ, nhất là trước khi đổi máy, đổi đường dẫn file, đổi trình duyệt hoặc chuyển sang hosting: dữ liệu lưu có thể không đi theo. Không xuất giáo trình trong bản sao.

Để khôi phục, chọn file JSON tối đa **5 MiB**. Ứng dụng kiểm tra toàn bộ phiên bản, cấu trúc, ID, điểm và thời điểm trước khi hiện tóm tắt. Chọn xác nhận mới **thay thế** toàn bộ; không gộp. Trước khi thay thế/đặt lại, ứng dụng yêu cầu trình duyệt tải bản sao hiện tại; hãy giữ file tải về. Hủy hoặc nhập lỗi giữ dữ liệu cũ. Lượt quiz/ôn đang dở kết thúc khi thay thế/đặt lại.

Dữ liệu lưu bị hỏng được giữ nguyên, có nút tải bản gốc và bắt đầu mới có xác nhận; thao tác học trong phiên không âm thầm ghi đè bản hỏng. Nếu có tab khác thay đổi dữ liệu, dừng ghi và chọn **Đồng bộ dữ liệu** để nhận bản mới; lượt đang làm cần bắt đầu lại. Nên học ở một tab để tránh mất các thao tác chưa nộp. Không có đồng bộ đa thiết bị.

Quiz dở chỉ giữ trong bộ nhớ trang: tải lại bắt đầu lượt mới. Điểm mới nhất, cao nhất và số lượt đã nộp lưu riêng; một lần đạt vẫn giữ bài hoàn thành dù lần làm sau điểm thấp hơn.

## Âm thanh, bàn phím và quyền riêng tư

Nghe chỉ hoạt động khi trình duyệt cung cấp Speech Synthesis và giọng tiếng Trung. Ưu tiên zh-CN; biến thể khác có nhãn ngôn ngữ. Thiếu giọng sẽ tắt nút nghe, vẫn học/hoàn thành bình thường, không đọc chữ Hán bằng giọng Anh/Việt. Có tốc độ chậm/bình thường và dừng; không tự phát hay xin micro. Các giọng có thể được nạp muộn.

Không bảo đảm giọng tổng hợp chạy offline trên mọi máy. Nếu giọng được trình duyệt đánh dấu dùng dịch vụ mạng, ứng dụng hỏi trước mỗi lượt phát; nhà cung cấp giọng có thể nhận nội dung chữ Hán được đọc. Bản ứng dụng không dùng analytics, tài khoản, backend hoặc gửi tiến độ ra mạng. Giọng tổng hợp và sơ đồ thanh điệu chỉ hỗ trợ luyện, không đo/chấm giọng của bạn.

Dùng Tab/Shift+Tab, Enter/Space để chọn đáp án, lật thẻ và chọn mảnh câu; có hoàn tác và xếp lại, không cần kéo thả. Hộp thoại giữ focus, Escape hủy và trả focus về nút mở. Pinyin/nghĩa có thể ẩn độc lập; phần câu hỏi cần bản dịch/pinyin để làm đề được giữ hiển thị. Điều hướng hash hỗ trợ Back/Forward.

## Đặt lên hosting tĩnh

Chỉ tải **`index.html`** lên thư mục gốc của bất kỳ hosting tĩnh nào cho phép HTML/JavaScript. Không cần build, endpoint, rewrite SPA, service worker hay khóa API. Tải lại giữ hash route. Ứng dụng không được xuất bản trong lần bàn giao này. Khi chuyển từ file sang HTTPS, xuất tiến độ ở bản cũ rồi nhập vào bản mới; localStorage của hai nơi tách nhau.

## Nguồn và kiểm tra dành cho người phát triển

`index.html` là bản dùng ngay. Nguồn có trong `src/`: `course.py` (72 bài), `core.js` (logic/validator/storage), `app.js` (giao diện), `style.css`, `shell.html`. Học liệu tự biên soạn, pinyin ghi thanh gốc; chú giải biến điệu riêng. Kiểm kê chi tiết và giới hạn ngôn ngữ trong [CONTENT_AUDIT.md](CONTENT_AUDIT.md).

Python 3.11+ với thư viện chuẩn đủ để tạo lại và kiểm kê:

```powershell
python scripts/build.py
python scripts/validate.py
```

Để chạy tương tác thật bằng Chrome/Edge đã cài (phụ thuộc **chỉ phục vụ phát triển**):

```powershell
python -m pip install playwright
python scripts/test_browser.py
```

Nếu trình duyệt nằm ngoài đường dẫn mặc định, đặt biến `CHROME_PATH` thành đường dẫn đầy đủ tới file thực thi. Không cần tải bộ trình duyệt của Playwright. Script dùng hồ sơ thử nghiệm tách biệt, không đọc/xóa tiến độ người học trong trình duyệt đang dùng. Kết quả, bản sao giả lập và ảnh chụp ở `test-artifacts/`. Đọc [TEST_REPORT.md](TEST_REPORT.md) để phân biệt kiểm tra đã chạy và phần NOT RUN.

Giới hạn: chưa thẩm định độc lập toàn bộ học liệu bởi giáo viên tiếng Trung; quiz là luyện nhận diện theo mẫu, không phải đo năng lực chuẩn hóa; âm thanh và lưu file tùy trình duyệt; bài nói/viết cần tự đối chiếu hoặc nhờ người có chuyên môn phản hồi. Không có thứ tự nét viết tay, nhận dạng giọng, chứng chỉ hoặc tài khoản trực tuyến.
