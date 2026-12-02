# Báo cáo kiểm thử

Ngày chạy: 02/12/2026 (Asia/Saigon). Báo cáo dựa trên lệnh đã thực thi, không thay bằng suy luận từ mã.

Môi trường: Google Chrome **158.0.8127.89**, Windows-10-10.0.26200-SP0; Python 3.11.9; Playwright; headless; mở `file://` với mạng bị tắt. Viewport 1440×1000 và 360×800. Hồ sơ thử nghiệm tách biệt, không dùng hồ sơ trình duyệt của người học.

## Kết quả thực tế

`python scripts/build.py`: tạo bản HTML tự chứa. `python scripts/validate.py`: PASS — 24 tuần / 72 bài / 631 mục từ / 672 câu; 532 trắc nghiệm, 70 điền từ, 70 xếp câu. Đoạn đọc bài 54 có 104 chữ Hán.

`python scripts/test_browser.py`: **62/62 mục PASS** (bao gồm dòng tổng hợp bộ kiểm tra logic). Không có lỗi JavaScript runtime trong luồng tương tác; không có request tài nguyên mạng bên ngoài. Một số tình huống lỗi được giả lập rõ ràng trong test, không khẳng định đã tạo mọi lỗi phần cứng thật.

Bản HTML đã kiểm tra (SHA-256): `c941b46d7305a8b7c14cf9108959d042e78311b5776b39d661fa95a29ea1241d`.

Bằng chứng: [kết quả JSON](test-artifacts/results.json), [môi trường](test-artifacts/environment.json), [ảnh desktop](test-artifacts/desktop.png), [ảnh 360px](test-artifacts/mobile.png). Ảnh chỉ hỗ trợ đánh giá bố cục; kết quả luồng dựa trên tương tác/assertion của script.

## Đối chiếu AC01–AC20

| ID | Kết quả | Bằng chứng và phạm vi |
| --- | --- | --- |
| AC01 | PASS | Mở file:// trong Chrome, context offline, không có request mạng ngoài file/blob/data; học, quiz, flashcard, xuất JSON hoạt động. |
| AC02 | PASS | Validator Python + JavaScript: 24 tuần, 72 bài, 432 câu bài, 240 câu tuần; ID và tham chiếu hợp lệ. Mở đủ 72 bài trong Chrome. |
| AC03 | PASS (kiểm kê) | 631 ID từ/cụm duy nhất; không trùng chữ Hán trong từ điển, đủ pinyin/nghĩa/ví dụ; tái dùng ID. Chất lượng ngôn ngữ xem AC20. |
| AC04 | PASS | Luồng click thực: mở bài không hoàn thành, xác nhận nội dung, đạt 5/6, tải lại còn hoàn thành; 8 từ bài đầu được đăng ký. |
| AC05 | PASS | Luồng thực đạt 4/6: không hoàn thành; có giải thích và nút làm lượt mới. |
| AC06 | PASS | Chấm mọi câu theo ID; đảo lựa chọn; token trùng chữ, chuỗi thay thế và token sai được kiểm tra bằng logic. Xếp câu/hoàn tác/Enter được thao tác thật. |
| AC07 | PASS | Làm lại bài đã đạt với điểm thấp hơn: giữ hoàn thành, điểm cao nhất 5/6, điểm mới nhất 2/6, từ ôn không thêm trùng. |
| AC08 | PASS | Kiểm tra đủ stage 0–5, khoảng 1/3/7/14/30, quên +10 phút; ôn chính thức thực, chụp 8 ID duy nhất, tăng bộ đếm một lần rồi chuyển thẻ. |
| AC09 | PASS | Ôn tự do thực: đánh giá bị tắt trước khi lật; Enter lật được; activity tăng, toàn bộ reviewState giữ nguyên. |
| AC10 | PASS | Tải JSON thật, hủy nhập bằng Escape, đặt lại có bản sao tải xuống, nhập xác nhận khôi phục cài đặt/tiến độ; so sánh bản sao logic đầy đủ. |
| AC11 | PASS | Nhập thực JSON hỏng, sai version, trên 5 MiB giữ nguyên state; logic còn từ chối ID/trường/điểm/ngày/counter/khóa nguy hiểm. |
| AC12 | PASS | Context chặn getter localStorage thực vẫn học/xuất được; dữ liệu hỏng giữ nguyên byte. Giả lập hết dung lượng giữ thay đổi trong phiên, có cảnh báo/xuất. |
| AC13 | PASS (fallback) | Context thiếu speech API/giọng Trung hoặc chỉ có giọng Anh: nút nghe tắt, không kẹt hoàn thành. Giọng đến muộn bật nút. Hợp đồng bộ đọc được mock kiểm tra; không nghe âm thật. |
| AC14 | PASS | Tìm thực xin chao, ni hao, 你好, lǜ/lv/lu:; lu không lấy 绿. Logic chuẩn hóa xử lý đ/Đ; bộ lọc đã học ra đúng 8 từ. |
| AC15 | PASS | Múi giờ Asia/Ho_Chi_Minh: ranh ngày 23:59/00:00, streak hôm nay/hôm qua/gap, hẹn đầu ngày. Thêm context New York kiểm tra ngày 23 và 25 giờ. |
| AC16 | PASS | Hai tab Chrome thật: tab sau phát hiện thay đổi, không ghi đè state cũ, đồng bộ nhận bản mới. Logic kiểm tra cả xóa khóa và bản hỏng bị tab khác thay. |
| AC17 | PASS (phạm vi đã chạy) | Viewport 360×800 trên 9 view không tràn document; Enter lật/xếp thẻ, hoàn tác, dialog giữ focus, Escape/trả focus được kiểm tra. Có ảnh desktop/mobile; chưa chạy thiết bị thật/screen reader. |
| AC18 | PASS | Nhập ghi chú giống HTML, tải lại vẫn giữ văn bản; tìm chuỗi img/onerror không thực thi. JSON không render trực tiếp thành HTML; mọi giá trị động được escape. |
| AC19 | PASS | Back/Forward thật, route sai có fallback; điều hướng không xóa tiến độ. Tiếp tục bài tuần 18 hiển thị nhãn tuần 18; mở đủ các bài không lỗi runtime. |
| AC20 | PARTIAL | Đã tự rà soát học liệu trong khi biên soạn đủ 72 bài; sửa hai câu tuần có từ vắng trong ngữ cảnh; kiểm kê mọi ví dụ/pinyin/nghĩa/đáp án và mức giới thiệu bằng validator. Chưa có rà soát độc lập bởi giáo viên; kiểm thử không chứng minh phát âm/giải thích luôn chính xác. |

## Các mục chưa chạy — NOT RUN

- Kiểm thử trực tiếp Firefox, Safari, Edge và trình duyệt trên điện thoại thật. Màn hình 360px ở đây là viewport Chrome desktop.
- Nghe và đánh giá chất lượng âm thanh phát ra loa, chất lượng giọng hệ điều hành, giọng mạng thật; không có người nghe bản ngữ kiểm chứng. Bộ mock chỉ kiểm tra lựa chọn giọng, payload chữ Hán, tốc độ, dừng và không tự phát.
- Kiểm tra với screen reader thật, phóng to trên nhiều thiết bị và toàn bộ hành trình chỉ dùng bàn phím. Các tương tác bàn phím trọng yếu đã chạy như bảng trên.
- Thẩm định độc lập toàn bộ học liệu bởi giáo viên tiếng Trung. Học liệu có tự rà soát; validator không thay được kiểm tra sư phạm/ngôn ngữ.
- Triển khai hosting thật: nhiệm vụ chỉ bàn giao cục bộ. README có hướng dẫn hosting tĩnh.

## Hướng dẫn kiểm tra thủ công bổ sung

1. Mở index.html trên thiết bị/trình duyệt muốn dùng. Ngắt mạng; học bài 1, xác nhận nội dung, thử 4/6 rồi 5/6, tải lại kiểm tra tiến độ.
2. Nếu có giọng Trung, nghe 你好, 一个, 一天, 不是 ở hai tốc độ; dừng giữa câu. Đối chiếu với người có chuyên môn, không coi giọng tổng hợp là chuẩn duy nhất.
3. Dùng Tab/Shift+Tab, Enter/Space hoàn tất một quiz, xếp câu và ôn thẻ; dùng Escape hủy nhập/reset, xác nhận focus quay lại đúng nút.
4. Xuất JSON, giữ bản sao ngoài trình duyệt; đặt lại rồi nhập. Mở hai tab và thay cài đặt ở một tab để xem thông báo đồng bộ ở tab kia.
5. Giáo viên rà từng bài theo manifest trong CONTENT_AUDIT.md: pinyin thanh gốc/biến điệu, bản dịch, lượng kiến thức mới, tính tự nhiên của hội thoại và đáp án. Ghi lỗi theo ID ổn định.

## Chi tiết các mục tự động

| Mục | Kết quả |
| --- | --- |
| Content validator | PASS |
| Content inventory | PASS |
| Every question correct and incorrect by ID | PASS |
| Reordered options still grade | PASS |
| Duplicate tokens and alternate valid sequences | PASS |
| 4/6 cannot pass, 5/6 passes exact threshold | PASS |
| No confirmation means no completion | PASS |
| First completion registers next local midnight once | PASS |
| Same attempt ID is idempotent | PASS |
| All remember stages and saturation | PASS |
| Forget resets and schedules ten minutes | PASS |
| Due snapshot and overdue count | PASS |
| Local day around UTC midnight | PASS |
| Streak today yesterday gap duplicates | PASS |
| Vietnamese normalization handles đ/Đ | PASS |
| Pinyin preserves ü and accepts v/u: | PASS |
| Valid backup roundtrip | PASS |
| Reject versions, missing keys, unknown fields | PASS |
| Reject invalid settings and impossible dates | PASS |
| Reject unknown/prototype dynamic IDs | PASS |
| Reject score overflow, best lower than latest, attempt zero | PASS |
| Reject invalid timestamps and completion evidence | PASS |
| Reject bad review state, log and notes | PASS |
| Reject invalid JSON and five MiB overflow | PASS |
| History cap with unique event IDs | PASS |
| Storage failure keeps session export | PASS |
| Corruption preserved without implicit overwrite | PASS |
| Revision mismatch blocks write, sync resumes | PASS |
| Invalid import cannot mutate current storage | PASS |
| Search input HTML remains string in notes | PASS |
| Entire course completes with unique vocabulary and 24 weekly passes | PASS |
| Quota write failure warns and exports the in-memory update | PASS |
| Deleted external storage also blocks stale writes | PASS |
| Corrupt storage cannot replace another tab without checking original bytes | PASS |
| Domain regression suite | PASS |
| file:// startup offline | PASS |
| First learning flow and confirmation | PASS |
| 4/6 stays incomplete; answers lock after confirmation | PASS |
| 5/6 completes and reload restores | PASS |
| Retry preserves best and completed status without duplicate vocabulary | PASS |
| Dictionary Chinese, pinyin, Vietnamese and ü variants; filters; safe search | PASS |
| Empty due state; keyboard flip; free review leaves schedule unchanged | PASS |
| Scheduled review snapshot; forget updates once then advances | PASS |
| Keyboard sentence ordering, undo and ID grading | PASS |
| Settings and notes persist; HTML-like notes remain text | PASS |
| Invalid JSON, wrong version and oversized imports preserve state | PASS |
| Export; cancel import/Escape; reset with backup; confirmed restore | PASS |
| Dialog focus containment, Escape and focus return | PASS |
| Two actual tabs detect stale state and sync | PASS |
| Browser Back/Forward and invalid route fallback | PASS |
| 360 px responsive screens without document overflow | PASS |
| Render every lesson | PASS |
| Actual blocked storage and absent speech API remain usable/exportable | PASS |
| Actual damaged persisted storage is not overwritten; export works | PASS |
| English-only voice list cannot read Chinese | PASS |
| Late Chinese voice arrival enables listen buttons | PASS |
| Speech provider contract and controls | PASS |
| Continue a distant lesson shows its actual week and title | PASS |
| Local calendar addition across 23-hour and 25-hour days | PASS |
| Final course screen after all lessons and weekly tests pass | PASS |
| No runtime page errors in interaction suite | PASS |
| No external network requests in offline file application | PASS |
