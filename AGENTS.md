# Prompt cho Codex triển khai ứng dụng tự học tiếng Trung

## Cách sử dụng

Đặt file này và `SPEC_HOC_TIENG_TRUNG.md` trong thư mục dự án. Mở thư mục bằng Codex, sau đó dùng đoạn sau làm yêu cầu:

```text
Đọc PROMPT_CODEX_HOC_TIENG_TRUNG.md và SPEC_HOC_TIENG_TRUNG.md trong thư mục hiện tại, rồi triển khai đầy đủ ứng dụng theo hai tài liệu. Bắt đầu viết mã và nội dung, kiểm tra, sửa lỗi và bàn giao các tệp đã yêu cầu; không chỉ trả lời kế hoạch.
```

Phần dưới là prompt đầy đủ, có thể dán trực tiếp vào Codex nếu cần.

---

Bạn là senior frontend engineer đồng thời có khả năng thiết kế học liệu tiếng Trung phổ thông cho người Việt mới bắt đầu.

Hãy xây dựng ứng dụng **Tiếng Trung Mỗi Ngày**, bám sát file `SPEC_HOC_TIENG_TRUNG.md` trong thư mục dự án. Tài liệu đó là nguồn yêu cầu sản phẩm chính. Nếu thiếu file, hãy yêu cầu cung cấp đúng file trước khi tự suy diễn một giáo trình khác.

### 1. Mục tiêu cần hoàn thành

Tạo công cụ tự học thực tế theo lộ trình 24 tuần, 45 phút/ngày, 6 ngày/tuần, dành cho người chưa học tiếng Trung. Giao diện và giải thích bằng tiếng Việt, nội dung tiếng Trung phổ thông với chữ giản thể và pinyin có dấu thanh.

Người dùng phải làm được luồng sau:

Mở ứng dụng → biết học gì hôm nay → ôn từ đến hạn → học bài → làm bài tập có giải thích → tự nói/viết → lưu tiến độ → hôm sau tiếp tục.

Hãy triển khai sản phẩm, không dừng ở wireframe, landing page, demo dashboard hoặc bản chỉ có vài bài học.

### 2. Hình thức bàn giao và giới hạn công nghệ

- Bản chạy chính là **một file `index.html` tự chứa** HTML, CSS, JavaScript và toàn bộ dữ liệu bài học.
- Mở bằng `file://` hoặc đặt nguyên file lên hosting tĩnh đều sử dụng được.
- Dùng JavaScript thuần; không React/Vue, không bundler hoặc bước npm install bắt buộc để người học chạy.
- Không CDN, font mạng, fetch JSON cục bộ, ES module import, backend, API key hoặc tài khoản đăng nhập.
- Không service worker trong bản này.
- Có thể có tệp nguồn và script kiểm tra bổ sung khi phát triển, nhưng bản HTML bàn giao phải độc lập.
- Không xuất bản website trong nhiệm vụ này. Bàn giao tệp cục bộ và hướng dẫn hosting tĩnh trong README.
- Nếu có dự án sẵn, đọc cấu trúc và hướng dẫn AGENTS.md đang áp dụng trước khi thay đổi; giữ các phần liên quan và không xóa tệp không thuộc phạm vi.

### 3. Nội dung học phải đầy đủ

1. Đủ 24 tuần × 3 bài = **72 bài hoàn chỉnh**, theo bản đồ chương trình trong spec.
2. Hướng tới **500–700 mục từ duy nhất**, báo số lượng thực; dùng lại ID cho cùng mục từ, không nhân bản để đạt chỉ tiêu.
3. Mỗi bài có mục tiêu, giải thích từ khái quát đến chi tiết, từ vựng, mẫu câu, ví dụ, hội thoại, thực hành và tự đánh giá.
4. Mỗi bài có ít nhất **6 câu kiểm tra**; mỗi tuần có **10 câu kiểm tra**, tổng tối thiểu **672 câu** gồm 432 câu theo bài và 240 câu theo tuần.
5. Toàn khóa có các bài trắc nghiệm nghĩa, nhận diện pinyin, điền chỗ trống bằng lựa chọn và xếp từ thành câu. Không ép bài phát âm đầu khóa dùng cấu trúc chưa học chỉ để đủ loại bài.
6. Từ và câu có chữ Hán, pinyin có dấu thanh, nghĩa tiếng Việt chính xác, đáp án và giải thích có ích.
7. Ví dụ và bài tập dùng kiến thức hiện tại hoặc đã học; chú giải từ mới ngoại lệ ngay tại chỗ.
8. Bài nói/viết tự do có gợi ý và rubric; không giả chấm tự động bằng cách so một câu mẫu.
9. Nội dung tự biên soạn; không sao chép nguyên giáo trình có bản quyền hoặc bịa nguồn tham khảo.
10. Không placeholder, lorem ipsum, nút không hoạt động, tuần trống hoặc nhãn “sắp ra mắt”.

Tách nội dung thành các nhóm có cấu trúc để tránh một hàm render khổng lồ. Mỗi entity có ID bền vững. Tạo validator kiểm tra số lượng, ID trùng, tham chiếu, trường bắt buộc và đáp án hợp lệ. Validator dữ liệu không thay cho đọc kiểm tra chất lượng ngôn ngữ.

### 4. Các chức năng bắt buộc

- **Hôm nay:** gợi ý buổi tiếp theo, từ đến hạn, tiếp tục bài đang học.
- **Lộ trình:** 24 tuần chia giai đoạn, mục tiêu và trạng thái; truy cập tự do mọi bài.
- **Bài học:** ẩn/hiện pinyin và nghĩa, chỉnh cỡ chữ, nghe nếu có giọng phù hợp, bài kiểm tra có phản hồi.
- **Từ vựng:** tìm chữ Hán, pinyin và nghĩa tiếng Việt; lọc tuần/từ đã học/từ khó.
- **Flashcard và ôn tập:** lật thẻ rồi đánh giá nhớ/chưa nhớ, lịch ôn đúng mục 6 của spec, ôn tự do tách khỏi thay đổi lịch ôn.
- **Tiến độ:** bài hoàn thành, kiểm tra tuần, số từ đã học/đến hạn, hoạt động và streak theo ngày địa phương.
- **Cài đặt:** 20/45/60 phút, ngày bắt đầu, hiển thị pinyin/nghĩa, chữ Hán và giọng đọc.
- **Dữ liệu:** lưu cục bộ, xuất JSON, nhập thay thế có kiểm tra và xác nhận, đặt lại có xác nhận.

### 5. Logic phải làm đúng

- Bài hoàn thành khi người dùng xác nhận đã học nội dung và đạt quiz ít nhất 80%; 6 câu cần 5 câu đúng. Làm tròn chỉ để hiển thị.
- Mở bài hoặc click vào tab không tự đánh dấu đã học.
- Điểm mới nhất và điểm cao nhất được lưu riêng. Làm lại không tăng số bài hoàn thành hay thêm trùng từ vào lịch ôn.
- Một lần nộp câu được chấm một lần trong lượt; không thay đáp án sau khi biết đáp án để nâng điểm.
- Chấm đáp án bằng ID, không dùng thứ tự hiển thị. Xử lý token trùng chữ trong bài xếp câu và các chuỗi đáp án hợp lệ.
- Lịch ôn: nhớ dùng khoảng cách `[1,3,7,14,30]` ngày theo stage; quên đặt stage về 0 và hẹn 10 phút sau. Chi tiết đăng ký từ, thời điểm và lượt ôn theo spec.
- Ngày học và streak dùng ngày địa phương; không cắt ngày từ ISO UTC. Trước hạn không có từ ôn thì hiển thị trạng thái trống hợp lý.
- Tìm kiếm tiếng Việt xử lý `đ`; tìm pinyin giữ phân biệt u/ü, hỗ trợ ü/v/u: như spec.
- Dữ liệu nhập được kiểm tra toàn bộ trước commit; sai version, ID, cấu trúc, kích thước hoặc điểm số phải báo lỗi và giữ dữ liệu cũ.
- localStorage có thể lỗi/bị chặn; có chế độ trong bộ nhớ, cảnh báo và xuất JSON. Dữ liệu hỏng không được âm thầm ghi đè.
- Có revision và xử lý thay đổi từ tab khác, tránh ghi đè trạng thái cũ.
- Render dữ liệu động an toàn; không eval hoặc thực thi HTML lấy từ JSON.

### 6. Âm thanh và nội dung phát âm

- Nếu có `speechSynthesis` và giọng tiếng Trung phù hợp, cho nghe chữ Hán với tốc độ chậm/bình thường và nút dừng.
- Nạp lại danh sách khi giọng được cung cấp muộn; ưu tiên zh-CN, ghi nhãn khi dùng biến thể tiếng Trung khác.
- Thiếu API hoặc giọng phù hợp phải có fallback; không đọc chữ Hán bằng giọng Việt/Anh và không khóa hoàn thành bài.
- Không tự phát âm thanh, không xin quyền micro, không có nút ghi âm giả, không tuyên bố chấm được phát âm.
- Không hứa giọng tổng hợp offline trên mọi máy; README ghi rõ giới hạn.
- Giảng thanh điệu, thanh nhẹ và biến điệu nhập môn cẩn thận. Dùng sơ đồ SVG tĩnh khi hữu ích; không coi hình thanh điệu là kết quả đo giọng.

### 7. Yêu cầu giao diện

Thiết kế công cụ học sáng, gọn, dễ tập trung, có cá tính vừa phải. Nội dung là trung tâm.

- Nền trắng/ngà, một màu nhấn xanh ngọc hoặc xanh lam, trạng thái đúng/sai có nhãn rõ.
- Desktop có điều hướng bên trái; mobile một cột với điều hướng gọn.
- Chữ Hán nổi bật, pinyin và giải thích đọc thoải mái; font hệ thống có fallback chữ Hán.
- Điều hướng trong cùng file có Back/Forward hoạt động; route sai có fallback.
- Có trạng thái trống, lỗi, không có âm thanh, đạt/chưa đạt và hoàn thành khóa.
- Toàn bộ chức năng cốt lõi dùng được bằng bàn phím; xếp câu không chỉ hỗ trợ kéo thả.
- Focus rõ, dialog quản lý focus, phản hồi đáp án có thể đọc bằng công cụ hỗ trợ.
- Dùng được ở màn hình 360px, không tràn ngang, tôn trọng giảm chuyển động.
- Không đưa thuật ngữ kỹ thuật như schemaVersion/revision lên luồng học thông thường.

### 8. Cách làm việc

1. Đọc spec, hướng dẫn dự án và kiểm tra các tệp hiện có.
2. Lập kế hoạch ngắn, xác định các mặc định từ spec rồi bắt đầu triển khai. Không dừng để hỏi lại lựa chọn công nghệ, màu sắc hoặc quy tắc đã có trong spec.
3. Xây một luồng học đầu tiên hoàn chỉnh để kiểm tra kiến trúc, sau đó hoàn thiện toàn bộ giáo trình và chức năng.
4. Soạn nội dung theo từng nhóm tuần, kiểm tra pinyin, dịch, đáp án và mức độ; giữ manifest để không bỏ sót.
5. Chạy validator, kiểm tra logic có rủi ro và kiểm tra giao diện; sửa lỗi phát hiện.
6. Duy trì cập nhật tiến độ ngắn gọn, báo điều đã hoàn thành và vấn đề thực tế.
7. Không dừng sau kế hoạch, sau bài mẫu hoặc sau nhóm tuần đầu. Các checkpoint là để kiểm tra trước khi tiếp tục.

Nếu có mâu thuẫn thật sự giữa tài liệu hoặc môi trường thiếu khả năng thiết yếu, nêu cụ thể tác động và lựa chọn xử lý. Không tự thay yêu cầu “đủ giáo trình” bằng nội dung minh họa. Chỉ nói đã kiểm tra những gì thực sự đã chạy.

### 9. Kiểm tra trước bàn giao

Đối chiếu AC01–AC20 trong spec. Tập trung kiểm tra có ý nghĩa cho:

- Kiểm kê 24 tuần/72 bài, số từ duy nhất, số câu, ID và tham chiếu.
- Chấm điểm, làm lại, lựa chọn bị xáo trộn và token trùng.
- Stage/hạn ôn, từ mới, quên, ôn tự do, ngày địa phương và streak.
- Lưu/khôi phục, import JSON hợp lệ/sai, không ghi đè khi lỗi, revision thay đổi.
- Mở file trực tiếp, chạy lõi khi không có mạng, thiếu giọng đọc và storage bị chặn.
- Luồng đầu tiên đến hoàn thành bài; tìm kiếm, flashcard, xuất/nhập; mobile và bàn phím.

Nếu có công cụ browser, kiểm tra tương tác thật và console; không chỉ chụp màn hình. Nếu không có, chạy những kiểm tra có thể thực hiện, cung cấp hướng dẫn kiểm tra thủ công và ghi phần chưa chạy là NOT RUN.

### 10. Tệp cần bàn giao

1. `index.html` — ứng dụng đầy đủ, dùng được ngay.
2. `README.md` — cách chạy, học, sao lưu/khôi phục, giới hạn và hosting tĩnh.
3. `CONTENT_AUDIT.md` — số lượng thực, bảng kiểm kê từng tuần, các vấn đề ngôn ngữ và giới hạn còn lại.
4. `TEST_REPORT.md` — kết quả kiểm tra thực tế theo tiêu chí nghiệm thu.
5. Các script kiểm tra cần thiết nếu có; không bắt người học cài chúng để dùng ứng dụng.

Trong phản hồi cuối, liệt kê tệp bàn giao, cách mở, số lượng nội dung thực tế, kiểm tra đã chạy và giới hạn còn lại. Ưu tiên kết quả cụ thể, không dùng các khẳng định chung như “đầy đủ mọi chức năng” khi chưa kiểm kê.

**Bắt đầu bằng việc đọc spec và triển khai ngay.**
