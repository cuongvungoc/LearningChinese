# Đặc tả ứng dụng tự học tiếng Trung cho người mới bắt đầu

Phiên bản: 1.0 — 02/12/2026  
Tên gợi ý: **Tiếng Trung Mỗi Ngày**  
Sản phẩm chính: một file `index.html` độc lập, mở trực tiếp trong trình duyệt.  
Ngôn ngữ giao diện và giải thích: tiếng Việt.

## 1. Bài toán và định hướng

Người học bắt đầu từ con số 0 thường không biết học gì trước, khó kết hợp pinyin với chữ Hán, học thuộc từ nhưng không tạo được câu và thiếu cơ chế ôn tập. Ứng dụng cần dẫn người học qua một lộ trình có nội dung thật, bài thực hành, phản hồi sau mỗi câu và tiến độ có thể tiếp tục vào hôm sau.

Luồng sử dụng cốt lõi:

1. Mở ứng dụng và thấy việc cần học hôm nay.
2. Ôn các từ đến hạn.
3. Học một bài ngắn theo thứ tự: mục tiêu → giải thích → ví dụ → thực hành.
4. Làm bài kiểm tra và đọc giải thích lỗi.
5. Lưu tiến độ, biết bước tiếp theo.

### 1.1 Người dùng và giả định

- Người Việt trưởng thành, chưa học tiếng Trung hoặc chỉ biết vài câu.
- Học tiếng Trung phổ thông, dùng chữ giản thể; pinyin hiển thị dấu thanh.
- Mục tiêu trước mắt là giao tiếp trong tình huống thông dụng và xây nền tảng đọc.
- Lộ trình mặc định: 24 tuần, 45 phút/ngày, 6 ngày/tuần.
- Học trên máy tính và điện thoại; một người dùng, lưu trên thiết bị đang dùng.
- Thời điểm bắt đầu và số phút/ngày do người học chọn, không cố định theo ngày phát hành.
- Không gắn mục tiêu 24 tuần với một chứng chỉ hay cam kết thông thạo.

### 1.2 Kết quả học tập mong muốn

Đây là mục tiêu định hướng, không phải bảo đảm kết quả:

- Nhận biết hệ thống pinyin, bốn thanh và thanh nhẹ; biết tự luyện các âm dễ nhầm.
- Tiếp cận khoảng 500–700 mục từ thông dụng trong toàn khóa, đếm theo ID từ duy nhất.
- Tự giới thiệu, hỏi đáp về gia đình, công việc, ăn uống, mua sắm, thời gian và đi lại.
- Hội thoại có chuẩn bị khoảng 3–5 phút về chủ đề quen thuộc.
- Đọc đoạn văn ngắn có phần lớn từ đã học, viết hoặc gõ đoạn ngắn về sinh hoạt.
- Biết phân biệt “đã gặp từ”, “đã ôn” và khả năng vận dụng thực tế.

## 2. Phạm vi phiên bản đầu tiên

### 2.1 Bắt buộc

| Nhóm | Yêu cầu |
| --- | --- |
| Lộ trình | Đủ 24 tuần, 3 bài mới/tuần, tổng 72 bài có nội dung hoàn chỉnh |
| Bài học | Giải thích bằng tiếng Việt, chữ Hán, pinyin, nghĩa, ví dụ, hội thoại và thực hành |
| Phát âm | Hướng dẫn pinyin, thanh điệu, lỗi thường gặp của người Việt |
| Từ vựng | Từ điển nội bộ, tìm kiếm, flashcard, ví dụ trong ngữ cảnh |
| Ôn tập | Lịch ôn đơn giản, có quy tắc rõ ràng và lưu trạng thái từng từ |
| Bài tập | Trắc nghiệm và sắp xếp từ thành câu; phản hồi có giải thích |
| Đánh giá | Kiểm tra mỗi bài, kiểm tra mỗi tuần, bài tự đánh giá cuối khóa |
| Tiến độ | Tiếp tục bài đang học, kết quả kiểm tra, từ đến hạn, nhật ký hoạt động |
| Âm thanh | Đọc bằng giọng tiếng Trung khi thiết bị cung cấp; có trạng thái dự phòng |
| Dữ liệu | Lưu cục bộ, xuất/nhập bản sao JSON, đặt lại có xác nhận |
| Trải nghiệm | Responsive, thao tác bàn phím, chữ rõ, trạng thái trống và lỗi đầy đủ |

Mọi tuần đều truy cập được; điều kiện hoàn thành không dùng để khóa bài tiếp theo. Không nghiệm thu bản chỉ có dashboard hoặc vài bài mẫu rồi đặt phần còn lại là “sắp ra mắt”.

### 2.2 Để sau

- Tài khoản, backend, cơ sở dữ liệu máy chủ và đồng bộ đa thiết bị.
- Thanh toán, mạng xã hội, bảng xếp hạng và thông báo đẩy.
- Chatbot AI, dịch tự động, API cần khóa bí mật.
- Nhận dạng giọng nói và chấm điểm phát âm tự động.
- Chấm nét viết tay, hoạt ảnh thứ tự nét của toàn bộ chữ Hán.
- Bộ đề luyện thi theo một phiên bản HSK cụ thể.
- PWA/service worker; không cần cho phương án mở trực tiếp một file HTML.

## 3. Cấu trúc chương trình học

### 3.1 Nhịp học một tuần

Để phù hợp việc học bằng ứng dụng, giữ 6 ngày học nhưng phân bố bài mới xen kẽ ôn tập:

| Buổi | Hoạt động chính |
| --- | --- |
| 1 | Bài A + nghe, nói theo |
| 2 | Ôn bài A + flashcard + thực hành tạo câu |
| 3 | Bài B + nghe, nói theo |
| 4 | Ôn bài A/B + thực hành tình huống |
| 5 | Bài C + luyện hội thoại |
| 6 | Ôn cả tuần + kiểm tra tuần + ghi âm ngoài ứng dụng hoặc tự nói |
| 7 | Nghỉ hoặc nghe lại bài quen thuộc |

Buổi học là thứ tự gợi ý, không bắt buộc gắn vào thứ Hai đến Chủ nhật. Bỏ một ngày không tự chuyển sang bài chưa học. Người học có thể học nhanh hoặc chậm hơn lịch.

### 3.2 Cấu trúc buổi 45 phút

| Phút | Hoạt động |
| --- | --- |
| 10 | Ôn từ và câu đã học |
| 10 | Học nhóm từ mới và mẫu câu |
| 10 | Nghe đoạn ngắn, xem lời thoại, nghe lại |
| 10 | Đọc theo, thay thông tin và tự nói |
| 5 | Viết/gõ 3 câu và ghi lại điều còn khó |

Hai tuần đầu ưu tiên khoảng một nửa thời gian cho nghe và phát âm, đồng thời nhận diện chữ trong các câu đang học. Có thể chọn mục tiêu 20/45/60 phút; thay đổi gợi ý khối lượng mỗi buổi, không làm mất nội dung hay tiến độ.

### 3.3 Bản đồ 24 tuần

Mỗi ô bài A/B/C là một bài riêng. Thứ tự từ đơn giản đến phức tạp; giới thiệu khái niệm trước khi yêu cầu vận dụng.

| Tuần | Bài A | Bài B | Bài C | Ngôn ngữ trọng tâm | Đầu ra thực hành |
| --- | --- | --- | --- | --- | --- |
| 01 | Pinyin là gì, âm tiết và lời chào | Bốn thanh, thanh nhẹ và số 0–10 | Tên, quốc tịch và giới thiệu ngắn | 我、你、叫、是; cấu trúc câu đơn | Nói 3–5 câu giới thiệu khi có chuẩn bị |
| 02 | Âm đầu và âm cuối | j/q/x, zh/ch/sh, z/c/s; ü | Nghe thanh, biến điệu nhập môn và ôn phát âm | Phân biệt âm; ghi chú biến điệu 你好, 一, 不 | Ghi âm hoặc tự nói lại đoạn giới thiệu |
| 03 | Tên và cách xưng hô | Quốc tịch, ngôn ngữ | Hỏi đáp về người khác | 吗、什么、谁; câu với 是 | Thực hiện 5 cặp hỏi đáp cá nhân |
| 04 | Thành viên gia đình | Tuổi và số đếm đến 100 | Giới thiệu gia đình | 的、几、多大; lượng từ 个 | Giới thiệu gia đình khoảng 1 phút |
| 05 | Nghề nghiệp | Nơi làm việc và học tập | Hỏi người khác làm gì | 在 chỉ địa điểm; 做、工作、学习 | Hội thoại về công việc/học tập |
| 06 | Những đồ vật quen thuộc | Có và không có | Ôn bản thân, gia đình, công việc | 有、没有、不; 这、那 | Giới thiệu bản thân khoảng 1 phút, trả lời 10 câu quen thuộc |
| 07 | Thứ, ngày và tháng | Giờ và thời điểm | Lịch hẹn đơn giản | 几点、星期、今天、明天 | Hỏi và nói ngày giờ |
| 08 | Buổi sáng và sinh hoạt | Đi làm, đi học và về nhà | Kể một ngày | Từ chỉ thời gian; 先…再… ở mức cơ bản | Kể lịch một ngày bằng 6–8 câu |
| 09 | Đồ ăn và đồ uống | Gọi món | Nêu mong muốn và lựa chọn | 想、要、喜欢; lượng từ 杯、碗 | Gọi món và xác nhận đơn giản |
| 10 | Giá tiền | Số lượng và thanh toán | Ôn ăn uống, lịch sinh hoạt | 多少、多少钱、块; số tiền | Hội thoại mua đồ/gọi món khoảng 2 phút |
| 11 | Quần áo và màu sắc | Chọn đồ và kích cỡ | Mua sắm có yêu cầu | 这个、那个; 太…了 | Trao đổi 6–8 lượt khi mua hàng |
| 12 | Các địa điểm | Hỏi vị trí | Hỏi đường ngắn | 在、哪里、前面、后面、左、右 | Hỏi đường bằng câu ngắn |
| 13 | Phương tiện | Đi đến một nơi | Khả năng và sự cho phép | 怎么去、坐; 会、能、可以 | Chọn cách đi và hỏi điều được phép |
| 14 | Hẹn gặp | Đổi giờ và xác nhận | Ôn mua sắm và đi lại | Thời gian + địa điểm + hành động | Hoàn thành tình huống thực tế 6–8 lượt |
| 15 | Sở thích | Thời gian rảnh | Rủ người khác tham gia | 喜欢、常常、一起 | Nói về sở thích và lời mời |
| 16 | Thời tiết | Cảm giác nóng/lạnh | Chọn hoạt động theo thời tiết | 很、有点儿; 因为…所以… | Giải thích một lựa chọn đơn giản |
| 17 | Cơ thể và cảm giác | Báo tình trạng không khỏe | Đề nghị nghỉ và nhờ giúp | 不舒服、疼、休息; câu nhờ đơn giản | Diễn đạt triệu chứng cơ bản, không đưa hướng dẫn y tế |
| 18 | Việc hôm qua | Trải nghiệm quen thuộc | Kể và so sánh | 了、过、比 ở các cách dùng cơ bản | Nói 2–3 phút; đọc đoạn 100–150 chữ với từ đã học |
| 19 | Kể một ngày bằng đoạn văn | Hỏi tiếp để duy trì hội thoại | Đọc thông báo ngắn | Ôn liên từ, thời gian và câu hỏi | Nối 8–10 câu thành đoạn có ý |
| 20 | Kế hoạch cuối tuần | Hẹn và thay đổi kế hoạch | Viết tin nhắn ngắn | 打算、想; ôn thời gian | Viết tin nhắn hẹn gặp và xác nhận |
| 21 | Đọc thực đơn | Đọc bảng giá và biển chỉ dẫn đơn giản | Tra cứu thông tin trong đoạn ngắn | Tái sử dụng từ cũ trong văn bản mới | Tìm đúng giá, giờ, địa điểm trong bài đọc |
| 22 | Nghe thông tin cá nhân | Nghe lịch và địa điểm | Nghe rồi chọn hành động phù hợp | Nghe câu ngắn có từ đã học | Ghi nhận thông tin chính; có bản đọc khi thiếu âm thanh |
| 23 | Ôn lỗi thường gặp | Hội thoại nhiều chủ đề | Chuẩn bị giới thiệu mở rộng | Ôn theo lỗi và nhóm từ đến hạn | Hội thoại có chuẩn bị 3–5 phút |
| 24 | Tổng ôn phát âm và mẫu câu | Bài đọc, viết và hội thoại cuối khóa | Tự đánh giá và lập kế hoạch tiếp | Củng cố, hạn chế thêm từ mới | Hồ sơ cuối khóa: đoạn nói, đoạn viết, bài kiểm tra |

### 3.4 Định lượng nội dung

- Đủ 72 bài, mỗi bài có mục tiêu rõ và nội dung khác nhau.
- Mỗi bài thông thường giới thiệu 6–10 từ/cụm từ; bài phát âm hoặc tổng ôn có thể ít hơn.
- Toàn khóa hướng tới 500–700 mục từ duy nhất, có báo cáo số lượng thực tế; không nhân bản từ để đạt chỉ tiêu.
- Mỗi bài có ít nhất 6 câu kiểm tra, 2 câu có giải thích kỹ lỗi dễ nhầm và 1 hoạt động tự nói/viết.
- Mỗi tuần có bài kiểm tra 10 câu. Đề tuần chỉ dùng kiến thức đã được giới thiệu đến tuần đó.
- Một câu có thể tái sử dụng từ cũ nhưng đề kiểm tra tuần phải có tình huống hoặc cách hỏi mới; không sao chép nguyên toàn bộ bài kiểm tra bài học.
- Tuần 24 có bài kiểm tra tuần và rubric tự đánh giá nói/viết; không tuyên bố ứng dụng đã chấm phát âm.
- Đọc dài và hội thoại tăng dần; không dùng văn bản vượt xa trình độ rồi dịch toàn bộ thay cho giảng giải.
- Gợi ý câu và rubric dùng để tự đối chiếu. Bài viết và bài nói tự do không tự nhận điểm đúng/sai bằng so khớp đơn giản.

## 4. Yêu cầu sư phạm và độ chính xác

### 4.1 Một bài học hoàn chỉnh

Thứ tự mặc định:

1. **Mục tiêu:** sau bài này làm được gì, điều kiện đầu vào, thời lượng gợi ý.
2. **Bức tranh chung:** tình huống sử dụng và ý nghĩa khái niệm mới bằng tiếng Việt.
3. **Kiến thức chính:** chia phần ngắn, định nghĩa rồi mới đi vào cách dùng.
4. **Từ vựng:** chữ Hán, pinyin, nghĩa trong bài, câu ví dụ có dịch.
5. **Mẫu câu:** cấu trúc, ví dụ, lỗi thường gặp và cách thay thông tin.
6. **Hội thoại:** 4–8 lượt ngắn; nhãn người nói; có bản dịch và pinyin ẩn/hiện.
7. **Thực hành có hướng dẫn:** nghe/đọc theo, thay tên/nghề/địa điểm, tự tạo câu.
8. **Kiểm tra:** ít nhất 6 câu, phản hồi và giải thích.
9. **Tự vận dụng:** nói hoặc viết vài câu; checklist tự đánh giá.
10. **Tiếp tục:** ôn từ của bài, học lại phần sai hoặc chuyển bài tiếp theo.

### 4.2 Quy tắc nội dung tiếng Trung

- Chữ giản thể nhất quán. Chỉ nêu phồn thể trong ghi chú phân biệt khi thật cần.
- Pinyin có dấu thanh và chính tả chuẩn, không dùng số thanh làm hiển thị mặc định.
- Giữ quy ước pinyin nhất quán; nếu hiển thị thanh gốc ở từ điển và cách đọc biến điệu ở chú thích thì ghi rõ.
- Ví dụ 你好: dạng từ điển `nǐ hǎo`, khi hai thanh 3 đứng liền nhau, âm đầu được đọc gần thanh 2; không nói mọi thanh 3 đều phải đọc đủ đường xuống–lên trong mọi ngữ cảnh.
- Thanh nhẹ được giải thích là đọc nhẹ và ngắn, không gán một cao độ cố định cho mọi trường hợp.
- Hướng dẫn bằng tiếng Việt chỉ hỗ trợ hiểu cách đặt miệng; không viết kiểu phiên âm tiếng Việt như nguồn phát âm chuẩn.
- Sơ đồ đường thanh điệu là hình minh họa khái niệm; không đóng vai trò đo/chấm giọng người học.
- Phân biệt rõ 不 và 没有 theo ngữ cảnh đã dạy; giải thích 了 theo ví dụ cụ thể, tránh quy về một “thì quá khứ” áp dụng cho mọi câu.
- Dịch theo nghĩa trong tình huống; hạn chế cách dịch sát từng chữ làm câu tiếng Việt sai tự nhiên.
- Chỉ dùng một đáp án đúng trong câu trắc nghiệm; nếu có nhiều cách diễn đạt đúng, thiết kế câu hỏi đủ chặt hoặc khai báo các đáp án hợp lệ.
- Từ mới trong ví dụ/hội thoại phải thuộc bài hiện tại hoặc bài trước; nếu cần ngoại lệ, có chú giải tại chỗ.
- Nội dung tự biên soạn; không sao chép nguyên bộ giáo trình hoặc gói âm thanh không có quyền sử dụng.
- Nếu có tra cứu tài liệu để soạn nội dung, ghi nguồn đã thật sự sử dụng trong tài liệu bàn giao; không tạo danh sách nguồn giả.

## 5. Các màn hình và hành vi

### 5.1 Hôm nay

- Hiển thị tuần/bài đang học, lời gợi ý tiếp theo và số từ đến hạn.
- Nút chính: “Tiếp tục học”; nút phụ: “Ôn từ hôm nay”.
- Checklist buổi học dựa trên hoạt động đã thực hiện, không tự đánh dấu khi chỉ mở trang.
- Có thể đổi mục tiêu thời gian mà không xóa dữ liệu.
- Người mới thấy bước “Bắt đầu từ phát âm”; người chưa có từ ôn thấy giải thích phù hợp.
- Hết nội dung hôm nay vẫn có lựa chọn ôn, đọc lại hoặc học tiếp.

### 5.2 Lộ trình

- Nhóm 24 tuần thành 6 giai đoạn: 1–2, 3–6, 7–10, 11–14, 15–18, 19–24.
- Mỗi tuần có mô tả, đầu ra, 3 bài và kiểm tra tuần.
- Trạng thái bài: chưa bắt đầu / đang học / đã hoàn thành.
- Mở tự do bài bất kỳ; hiển thị phần kiến thức nên học trước khi cần.
- Tìm theo số tuần, tên bài và chủ đề; nút quay lại không làm mất vị trí đang học.

### 5.3 Bài học

- Trình bày theo thứ tự mục 4.1, chia các khối đọc dễ theo dõi.
- Chữ Hán có thể chọn cỡ vừa/lớn; pinyin và nghĩa có thể ẩn/hiện độc lập.
- Nút nghe chỉ xuất hiện ở nội dung có thể đọc; trạng thái khả dụng được kiểm tra thực tế.
- Nhớ bài và phần nội dung đã truy cập để tiếp tục; mở phần không tự tính là đã hiểu.
- Có nút “Tôi đã học nội dung”; đây là xác nhận của người dùng.
- Hoàn thành bài yêu cầu xác nhận trên và điểm kiểm tra đạt ít nhất 80%.
- Với 6 câu, cần ít nhất 5 câu đúng; tính theo điểm chính xác trước khi làm tròn để hiển thị.
- Làm lại nhiều lần được; lưu điểm mới nhất, điểm cao nhất và số lần thử.
- Một lần đạt vẫn giữ trạng thái hoàn thành; nếu muốn học lại có thể mở lại bình thường.

### 5.4 Từ vựng và flashcard

- Tìm theo chữ Hán, pinyin có/không dấu, nghĩa tiếng Việt có/không dấu.
- Lọc theo tuần, từ đã học, từ đến hạn, từ đánh dấu khó.
- Flashcard mặc định mặt trước chữ Hán; mặt sau pinyin, nghĩa và ví dụ. Có chế độ đảo nghĩa → chữ Hán.
- Các nút đánh giá chỉ bật sau khi lật thẻ: “Chưa nhớ”, “Đã nhớ”.
- Đánh dấu khó là cờ độc lập, không tự tăng mức ghi nhớ.
- Xem thử từ chưa học không tự ghi nhận đã học hay đưa toàn bộ từ điển vào lịch ôn.
- Khi lần đầu hoàn thành một bài, đưa các từ mới của bài vào lịch ôn, hạn đầu vào ngày hôm sau.
- Mỗi từ chỉ có một trạng thái ôn toàn cục dù xuất hiện trong nhiều bài.

### 5.5 Bài tập và kiểm tra

Loại bắt buộc:

1. Chọn nghĩa đúng từ chữ Hán hoặc câu ngắn.
2. Chọn pinyin đúng; các lựa chọn có thể khác thanh điệu để luyện nhận diện.
3. Điền chỗ trống bằng cách chọn từ trong các lựa chọn.
4. Sắp xếp các mảnh câu bằng cách bấm hoặc thao tác bàn phím; có hoàn tác và đặt lại.

Không bắt buộc nhập trực tiếp dấu thanh trong phiên bản đầu. Bài nghe trắc nghiệm là phần bổ sung khi âm thanh khả dụng; câu đó không được chặn hoàn thành khi thiết bị thiếu giọng đọc.

Quy tắc chấm:

- Mỗi câu chấm 1 điểm; nộp từng câu và khóa đáp án sau lần nộp đầu trong một lượt làm.
- Người học có thể xem giải thích ngay sau khi nộp; không được đổi đáp án để tăng điểm trong cùng lượt.
- Bài kiểm tra nộp khi mọi câu đã có câu trả lời được xác nhận. Làm lại tạo lượt mới, giữ lịch sử tổng hợp cũ.
- Tính phần trăm bằng `correct / total * 100`; chỉ làm tròn để hiển thị.
- Mọi lựa chọn và mảnh câu dùng ID ổn định, không chấm theo vị trí sau khi xáo trộn.
- Hai mảnh cùng chữ phải có token ID khác nhau để chọn/hoàn tác chính xác; chấp nhận hoán đổi các token giống hệt nếu tạo cùng chuỗi hợp lệ.
- Nếu có nhiều thứ tự câu đúng, khai báo nhiều chuỗi đáp án hợp lệ hoặc viết lại bài để chỉ có một trật tự đúng.
- Giải thích phải cho biết lý do đúng, điểm dễ nhầm và ví dụ sửa lỗi.

### 5.6 Tiến độ

- Số bài hoàn thành / 72; số tuần hoàn thành / 24.
- Tuần hoàn thành khi đủ 3 bài hoàn thành và kiểm tra tuần đạt ít nhất 80% (8/10).
- Phần trăm lộ trình = số bài hoàn thành / 72, ghi nhãn rõ; không trộn bài kiểm tra tuần vào mẫu số này.
- “Từ đã học” = số từ duy nhất đã được đưa vào lịch ôn; “đến hạn” = hạn ôn đã tới; không gọi toàn bộ từ đã học là “thành thạo”.
- Lịch 7/30 ngày và ngày học liên tiếp tính theo ngày địa phương, không theo ngày UTC.
- Một ngày được tính có học khi nộp bài kiểm tra hoặc đánh giá ít nhất một thẻ sau khi lật; mở trang không tính.
- Streak hiện tại nối đến hôm nay hoặc hôm qua. Nếu hôm nay chưa học, chuỗi đến hôm qua vẫn được hiển thị; bỏ trống cả hôm qua thì chuỗi hiện tại bằng 0.
- Nhật ký có ID sự kiện/lượt làm để tránh đếm hai lần khi tải lại trang.
- Không tự nhận thời gian mở tab là thời gian học. Không bắt buộc bộ đếm thời gian ở phiên bản đầu.

### 5.7 Cài đặt và bản sao dữ liệu

- Thay mục tiêu 20/45/60 phút, ngày bắt đầu, cỡ chữ, pinyin, nghĩa và giọng đọc.
- Xuất JSON chứa trạng thái người học, phiên bản dữ liệu và thời điểm xuất; không cần xuất lại toàn bộ giáo trình.
- Nhập JSON với kiểm tra cấu trúc trước khi thay đổi dữ liệu đang dùng.
- Nhập bản sao dùng chế độ **thay thế**, không merge; xem tóm tắt và xác nhận trước khi thay thế.
- Tải bản sao hiện tại trước thao tác thay thế hoặc đặt lại.
- Đặt lại tiến độ dùng hộp xác nhận rõ hậu quả; không reset chỉ vì đổi mục tiêu ngày.
- Nếu đang làm dở quiz hoặc lượt ôn, thông báo lượt đang làm sẽ kết thúc trước khi nhập/đặt lại và yêu cầu xác nhận.

## 6. Ôn tập cách quãng: thuật toán tối thiểu

Đây là lịch ôn thực dụng do sản phẩm quy định, không quảng bá như thang đo khoa học về trí nhớ.

Trạng thái mỗi từ:

```json
{
  "vocabularyId": "v-nihao",
  "stage": 0,
  "dueAt": "2026-12-04T02:00:00.000Z",
  "lastReviewedAt": null,
  "reviewCount": 0,
  "lapseCount": 0,
  "isDifficult": false
}
```

- `stage` nằm trong 0–5. Dãy khoảng cách ôn: `[1, 3, 7, 14, 30]` ngày.
- Đưa từ mới vào ôn: stage = 0, dueAt là đầu ngày hôm sau theo giờ địa phương, chuyển thành ISO để lưu.
- Đánh giá “Đã nhớ”: lấy khoảng cách ở vị trí `min(stage, 4)`; hẹn đầu ngày sau số ngày tương ứng tính từ ngày ôn; tăng stage tối đa 5.
- Đánh giá “Chưa nhớ”: stage = 0, tăng lapseCount, dueAt = thời điểm hiện tại + 10 phút.
- Mỗi lần đánh giá tăng reviewCount và cập nhật lastReviewedAt.
- Lượt ôn chụp danh sách các từ đến hạn tại lúc bắt đầu; mỗi từ xuất hiện tối đa một lần trong lượt. Từ “Chưa nhớ” sẽ trở lại ở lượt mới sau khi đến hạn, không lặp vô hạn trong một lượt.
- Nếu chưa có từ đến hạn, có thể “Ôn tự do”. Chế độ này ghi hoạt động học nhưng không thay stage, dueAt, reviewCount hay lapseCount.
- Trễ nhiều ngày không tự nhân số lần ôn; hẹn tiếp theo tính từ ngày người dùng thực sự ôn.
- Hai tab đồng thời: trước khi ghi đọc trạng thái mới nhất; nếu revision đã đổi, yêu cầu tải lại trạng thái thay vì ghi đè dữ liệu cũ. Bản đầu không cần cộng gộp đồng thời.
- Dùng phép cộng ngày theo lịch địa phương, không lấy 24 giờ nhân số ngày cho mọi phép tính lịch. Chuẩn hóa đầu ngày bằng đối tượng ngày địa phương; không lấy `toISOString().slice(0,10)` làm khóa ngày học.

Ví dụ, ôn “Đã nhớ” ngày 01/12 khi stage = 0 → hẹn 02/12, stage = 1. Tiếp tục nhớ ngày 02/12 → hẹn 05/12, stage = 2. Nếu quên ngày 05/12 lúc 09:00 → hẹn 09:10 cùng ngày, stage = 0.

## 7. Âm thanh và luyện phát âm

- Có thể dùng `speechSynthesis` nếu trình duyệt cung cấp và có giọng tiếng Trung phù hợp; kiểm tra khả năng tại runtime.
- Ưu tiên giọng `zh-CN`, tiếp theo giọng tiếng Trung phù hợp khác với nhãn biến thể rõ ràng. Không tự chọn giọng tiếng Việt/Anh để đọc chữ Hán.
- Tải danh sách giọng cả lúc khởi tạo và khi nhận thay đổi danh sách. Cho chọn giọng nếu có nhiều giọng phù hợp.
- Chỉ phát sau thao tác người dùng; hỗ trợ dừng và tốc độ chậm/bình thường. Hủy lượt cũ trước khi đọc lượt mới, tránh chồng nhiều câu.
- Nội dung gửi đọc là chữ Hán, không phải bản dịch tiếng Việt hoặc chuỗi pinyin.
- Nếu không có API hoặc không có giọng phù hợp: tắt nút nghe, giải thích ngắn và giữ nguyên phần học bằng chữ.
- Không cam kết âm thanh hoạt động offline trên mọi thiết bị. Giọng tổng hợp là phương tiện hỗ trợ, chất lượng và khả dụng tùy thiết bị.
- Nếu nền tảng cho biết giọng đọc dùng dịch vụ mạng, hiển thị thông tin này trước khi dùng; không khẳng định dữ liệu đọc luôn được xử lý hoàn toàn trên máy.
- Không tự xin quyền micro. Hoạt động ghi âm ở bản đầu là hướng dẫn người dùng dùng công cụ họ có hoặc tự nói; không hiển thị nút ghi âm giả.
- Phần phát âm có sơ đồ thanh điệu SVG tĩnh đúng quy ước, ví dụ cặp âm và hướng dẫn tự đối chiếu; không cần tạo ảnh bằng AI.

## 8. Thiết kế giao diện

### 8.1 Định hướng

Phong cách sáng, điềm tĩnh, phù hợp một công cụ học cá nhân. Nền trắng/ngà, màu nhấn xanh ngọc hoặc xanh lam; dùng một màu nhấn chính. Đỏ dùng có chủ đích cho lỗi hoặc đánh dấu thanh khi đã có giải thích.

- Desktop: điều hướng bên trái; nội dung giữa; mục tiêu/tiến độ phụ nếu còn chỗ.
- Mobile: điều hướng gọn hoặc thanh dưới; bài học một cột; không tràn ngang.
- Điều hướng chính: Hôm nay / Lộ trình / Từ vựng / Ôn tập / Tiến độ. Cài đặt đặt ở vị trí dễ tìm.
- Các màn hình là các view trong cùng file, có hash route hoặc cơ chế tương đương. Back/Forward trình duyệt phải hoạt động hợp lý.
- Dòng giải thích tiếng Việt không quá dài; chữ Hán lớn hơn phần chú thích và có khoảng dòng thoáng.
- Font hệ thống có fallback chữ Hán; không phụ thuộc tải font bên ngoài.
- Cỡ chữ thân bài khoảng 16–18px; chữ Hán trong thẻ khoảng 30–40px, có tùy chỉnh.
- Luôn dùng chữ hoặc biểu tượng kèm nhãn cho đúng/sai, không dựa vào màu đơn thuần.
- Tránh hiệu ứng gây phân tâm; tôn trọng lựa chọn giảm chuyển động.

### 8.2 Trạng thái cần thiết

- Chưa có tiến độ; chưa có từ đến hạn; tìm kiếm không có kết quả.
- Chưa trả lời đủ câu; đã nộp; đạt; cần ôn lại; đã hoàn thành khóa.
- Không có giọng đọc; lưu trữ bị chặn/hết dung lượng; dữ liệu hỏng; bản sao không hợp lệ.
- Nhập dữ liệu thành công; người dùng hủy thay thế; revision thay đổi do tab khác.
- Route không tồn tại: thông báo và nút về Hôm nay, không trắng trang.

### 8.3 Accessibility

- HTML ngữ nghĩa, nhãn cho điều khiển, focus nhìn thấy, thứ tự Tab hợp lý.
- Các thao tác flashcard, quiz, xếp câu đều dùng được bằng bàn phím; không chỉ kéo thả.
- Vùng chữ Hán đặt `lang="zh-CN"`, trang đặt `lang="vi"`.
- Hộp thoại quản lý focus, hỗ trợ Escape và trả focus về nút mở khi đóng.
- Phản hồi đáp án dùng vùng thông báo phù hợp, không tự chuyển câu trước khi người dùng đọc xong.
- Tương phản dễ đọc, vùng chạm khoảng 44px trở lên, dùng được ở màn hình rộng 360px và khi phóng to.

## 9. Kiến trúc và dữ liệu

### 9.1 Công nghệ và đóng gói

- HTML5, CSS, JavaScript thuần. Sản phẩm chạy là `index.html` tự chứa CSS, JavaScript và dữ liệu bài học.
- Không React/Vue, không bundler bắt buộc, không npm install để người học mở được sản phẩm.
- Không CDN, font mạng, fetch file JSON cục bộ, ES module import, API cần internet hoặc backend để chạy tính năng cốt lõi.
- Mở được bằng `file://`; cũng chạy khi đặt nguyên file lên hosting tĩnh.
- Không có service worker trong bản này.
- Trong quá trình phát triển có thể có script kiểm tra hoặc dữ liệu nguồn riêng; bản bàn giao vẫn phải có file HTML tự chứa.
- Tách phần bên trong rõ: dữ liệu giáo trình, kiểm tra dữ liệu, lưu trữ, thuật toán ôn, chấm bài, âm thanh, điều hướng và render.
- Mỗi bài/từ/câu hỏi có ID ổn định; không dùng index mảng làm định danh bền vững.

### 9.2 Mô hình dữ liệu nội dung

Các entity tối thiểu:

```text
Course: id, contentVersion, title, locale, weeks, lessons, vocabulary, assessments
Week: id, order, title, goals, lessonIds[3], assessmentId
Lesson: id, weekId, order, title, objectives, prerequisites, estimatedMinutes,
        sections, vocabularyIds, grammarPoints, dialogue, practiceTasks,
        assessmentId, selfAssessment
Vocabulary: id, hanzi, pinyin, meaningVi, tags, introducedInLessonId, examples
Example: id, hanzi, pinyin, meaningVi
Assessment: id, kind(lesson|week), ownerId, questions
Question: id, type, promptVi, stimulus, options?, tokens?, correctOptionId?,
          acceptedTokenSequences?, explanationVi, relatedVocabularyIds
```

`stimulus` có thể là một câu tiếng Trung hoặc ngữ cảnh; `options` và `tokens` là các object có ID và nhãn. Không khai báo đáp án bằng số thứ tự hiển thị.

- Hai mục từ cùng chữ nhưng khác nghĩa chỉ tách ID khi thật sự là hai mục giảng dạy khác; ghi chú rõ. Tái sử dụng cùng nghĩa phải dùng lại ID.
- Mỗi từ có ít nhất một câu ví dụ gồm chữ Hán, pinyin và nghĩa tiếng Việt.
- Bài tổng ôn có thể dùng lại toàn bộ vocabularyIds từ bài trước; không tạo bản sao từ.
- Câu hỏi tham chiếu từ/cấu trúc đã được giới thiệu; trình kiểm tra phải báo tham chiếu bị thiếu.

### 9.3 Ví dụ dữ liệu hợp lệ

Đây là một từ và một câu hỏi minh họa schema, không đại diện cho toàn bộ nội dung phải bàn giao.

```json
{
  "vocabulary": {
    "id": "v-nihao",
    "hanzi": "你好",
    "pinyin": "nǐ hǎo",
    "meaningVi": "Xin chào",
    "tags": ["chao-hoi"],
    "introducedInLessonId": "w01-l01",
    "examples": [
      {
        "id": "ex-nihao-01",
        "hanzi": "你好！",
        "pinyin": "Nǐ hǎo!",
        "meaningVi": "Xin chào!"
      }
    ]
  },
  "question": {
    "id": "w01-l01-q01",
    "type": "multipleChoice",
    "promptVi": "你好 dùng để làm gì?",
    "stimulus": {"hanzi": "你好", "pinyin": "nǐ hǎo"},
    "options": [
      {"id": "greet", "label": "Chào hỏi"},
      {"id": "thank", "label": "Cảm ơn"},
      {"id": "goodbye", "label": "Tạm biệt"}
    ],
    "correctOptionId": "greet",
    "explanationVi": "你好 là lời chào thông dụng. Pinyin ghi thanh gốc nǐ hǎo; khi nói liền, thanh 3 đầu thường biến thành thanh 2.",
    "relatedVocabularyIds": ["v-nihao"]
  }
}
```

### 9.4 Trạng thái người học

Khóa lưu trữ gợi ý: `zhBeginner.state.v1`.

```text
schemaVersion: 1
contentVersion: string
revision: integer >= 0
settings: dailyMinutes(20|45|60), startDate(YYYY-MM-DD), showPinyin,
          showMeaning, chineseFontSize, selectedVoiceKey, speechRate
navigation: lastLessonId, lastSectionId
lessonProgress: map lessonId -> startedAt, contentConfirmedAt, completedAt
assessmentProgress: map assessmentId -> latestScore, bestScore, attemptCount
reviewState: map vocabularyId -> trạng thái ở mục 6
activityLog: list các sự kiện có id, occurredAt, localDate, type, entityId
updatedAt: ISO timestamp
```

- Phần trăm tiến độ và tổng từ đến hạn được tính từ dữ liệu gốc, không lưu các bản tổng dễ lệch.
- Điểm và số lần làm bài lấy từ assessmentProgress theo assessmentId; không lưu bản sao điểm trong lessonProgress.
- `latestScore`/`bestScore` lưu correct và total; không chỉ lưu số phần trăm đã làm tròn.
- Lượt quiz đang làm giữ trong bộ nhớ; nếu tải lại thì bắt đầu lượt mới, không ghi một lượt chưa nộp thành đã làm. Nêu rõ điều này trên giao diện quiz.
- Trạng thái phiên bản 1 không cần lưu từng đáp án của mọi lần làm; giữ tổng số lần và điểm mới nhất/cao nhất.
- `activityLog` chỉ lưu sự kiện học cần thiết, không ghi từng lần bấm hoặc toàn văn ghi chú; giữ tối đa 5.000 sự kiện mới nhất và thông báo giới hạn thống kê khi đã cắt lịch sử.
- Khi đổi ngày bắt đầu chỉ đổi lịch gợi ý; không dịch chuyển lịch ôn thực tế hay xóa lịch sử.

### 9.5 Lưu trữ và phục hồi

- Đọc/ghi localStorage trong try/catch. Thử khả năng lưu trước khi báo đã lưu.
- Mở qua `file://` không được giả định lưu trữ hoạt động giống nhau trên mọi trình duyệt. Khi bị chặn, chuyển sang trạng thái trong bộ nhớ, hiện “Tiến độ chỉ được giữ trong phiên này” và vẫn cho xuất JSON.
- Khi đổi đường dẫn file hoặc origin hosting, tiến độ có thể không đi theo; README hướng dẫn xuất/nhập để chuyển.
- Dữ liệu hỏng không được âm thầm ghi đè: giữ bản gốc để tải xuống, thông báo lỗi và cho chọn bắt đầu mới.
- Import giới hạn 5 MiB; kiểm tra JSON, schemaVersion, kiểu dữ liệu, phạm vi giá trị, ID nội dung, điểm số và timestamp hợp lệ.
- Version mới hơn chưa hỗ trợ: từ chối với thông báo; contentVersion khác: chỉ nhận nếu có migration/ID mapping tường minh. Không tự bỏ dữ liệu không hiểu.
- Dùng whitelist trường và kiểm tra ID bằng Map/Set; từ chối khóa nguy hiểm như `__proto__`, `prototype`, `constructor` trong phần dữ liệu có khóa động.
- Chỉ commit sau khi toàn bộ bản nhập hợp lệ và người học xác nhận. Import lỗi không làm thay đổi trạng thái hiện có.
- Lưu thất bại phải báo đúng trạng thái, không hiện thông báo thành công.
- Mọi thay đổi bền vững tăng revision; xử lý sự kiện storage từ tab khác và kiểm tra revision trước khi ghi.

### 9.6 Tìm kiếm và bảo vệ dữ liệu

- Pinyin và nghĩa tiếng Việt có chỉ mục chuẩn hóa riêng; chuẩn hóa dấu ở trường tiếng Việt phải xử lý cả `đ/Đ`.
- Với pinyin, coi `ü`, `u:`, `v` là cùng một cách nhập khi tìm; giữ `u` và `ü` khác nhau. Ví dụ `lü`, `lv`, `lu:` tìm được cùng nhóm; `lu` không bị ép thành `lü`.
- Có thể thêm chỉ mục số thanh như `ni3 hao3` nếu triển khai chính xác; không bắt buộc ở bản đầu.
- Render nội dung nhập/ghi chú/tìm kiếm bằng textContent hoặc DOM an toàn, không eval và không chèn trực tiếp HTML từ JSON.
- Nếu dựng template HTML cho nội dung tĩnh, dữ liệu động phải được escape đúng ngữ cảnh.
- Không thu thập dữ liệu cá nhân, không analytics hoặc gửi tiến độ ra mạng. Âm thanh có thể phụ thuộc giọng do hệ điều hành/trình duyệt cung cấp như mục 7.
- Không yêu cầu người dùng nhập khóa API.

## 10. Tiêu chí nghiệm thu

| ID | Tình huống kiểm tra | Kết quả bắt buộc |
| --- | --- | --- |
| AC01 | Mở index.html khi không có mạng | Các màn hình, đủ giáo trình, quiz, flashcard và xuất dữ liệu vẫn dùng được; âm thanh có trạng thái riêng |
| AC02 | Kiểm kê nội dung | 24 tuần, 72 bài, tối thiểu 432 câu kiểm tra bài và 240 câu kiểm tra tuần, mọi tham chiếu hợp lệ |
| AC03 | Kiểm kê từ vựng | Báo số ID từ duy nhất; mục tiêu 500–700, đủ pinyin/nghĩa/ví dụ; không nhân bản để tăng số |
| AC04 | Học một bài và đạt 5/6 | Xác nhận nội dung + quiz đạt mới hoàn thành; tải lại giữ trạng thái nếu lưu trữ khả dụng |
| AC05 | Bài có 6 câu, đạt 4/6 | Không đánh dấu hoàn thành; cho xem giải thích và làm lại |
| AC06 | Xáo trộn lựa chọn hoặc có token trùng | Đáp án vẫn được chấm theo ID/chuỗi hợp lệ, không theo vị trí cũ |
| AC07 | Hoàn thành lại bài đã đạt | Không thêm lần nữa cùng từ vào reviewState; không tăng tổng bài hoàn thành |
| AC08 | Ôn từ stage 0 rồi nhớ/quên | DueAt, stage và bộ đếm thay đổi đúng thuật toán; mỗi từ tối đa một lần/lượt |
| AC09 | Ôn tự do một từ | Có hoạt động học; lịch ôn và bộ đếm review chính thức không đổi |
| AC10 | Xuất, đặt lại, nhập bản sao | Khôi phục đúng tiến độ, điểm, cài đặt, lịch ôn; xác nhận trước thay thế |
| AC11 | Nhập JSON hỏng, quá lớn hoặc sai version | Báo lỗi rõ, dữ liệu hiện có giữ nguyên |
| AC12 | localStorage bị chặn hoặc dữ liệu lưu hỏng | Không crash/âm thầm ghi đè; có cảnh báo và đường xuất dữ liệu |
| AC13 | Không có giọng tiếng Trung | Học tiếp được; không đọc bằng giọng sai ngôn ngữ; không có bài bắt buộc bị kẹt |
| AC14 | Tìm “xin chao”, “ni hao”, chữ Hán và lü/lv/lu: | Trả kết quả đúng quy tắc chuẩn hóa; không làm mất phân biệt u/ü |
| AC15 | Hoạt động gần nửa đêm địa phương | Ngày học, streak và hạn ôn đúng ngày địa phương |
| AC16 | Có thay đổi từ tab khác | Không ghi đè mù bằng trạng thái cũ; hiển thị yêu cầu đồng bộ/tải lại |
| AC17 | Dùng bàn phím và màn hình 360px | Điều hướng, xếp câu, lật thẻ, trả lời và hộp thoại đều dùng được; không tràn ngang |
| AC18 | Nhập chuỗi giống HTML/script | Hiển thị dạng văn bản, không thực thi |
| AC19 | Back/Forward và route không tồn tại | Trở về view hợp lý hoặc màn hình fallback; không mất tiến độ |
| AC20 | Kiểm tra chất lượng nội dung | Đọc kiểm tra toàn bộ 72 bài; phát âm, từ, pinyin, dịch và đáp án nhất quán; không lorem ipsum/“sắp ra mắt” |

Không được tuyên bố đã chạy kiểm tra trên thiết bị hoặc trình duyệt nếu chỉ suy luận từ mã. Ghi rõ kiểm tra tự động, kiểm tra thủ công và phần chưa kiểm tra.

## 11. Trình tự triển khai

Các chặng là checkpoint kỹ thuật, không phải lý do dừng sau bản mẫu:

1. Đọc yêu cầu, lập cấu trúc dữ liệu và manifest 24 tuần/72 bài; xác định ID ổn định.
2. Làm một lát cắt hoàn chỉnh: bài đầu, quiz, flashcard, lưu và tiếp tục học. Kiểm tra luồng cốt lõi trước khi nhân rộng nội dung.
3. Soạn đủ nội dung 24 tuần; kiểm tra từng nhóm về từ, pinyin, dịch, đáp án và độ khó.
4. Hoàn thiện review, tiến độ, tìm kiếm, xuất/nhập và trạng thái lỗi.
5. Tích hợp âm thanh tùy khả năng, responsive và accessibility.
6. Kiểm kê nội dung, chạy kiểm tra logic quan trọng, kiểm tra UI và chế độ file://; sửa lỗi trước bàn giao.

Ưu tiên nội dung đúng và luồng học hoàn chỉnh trước các hiệu ứng trang trí. Nếu môi trường không có công cụ kiểm tra nào đó, ghi rõ giới hạn và cung cấp cách chạy; không thay nội dung thực bằng placeholder để rút ngắn công việc.

## 12. Tệp bàn giao khi Codex triển khai

- `index.html`: toàn bộ ứng dụng và nội dung, mở trực tiếp được.
- `README.md`: cách mở, nhịp học, lưu tiến độ, sao lưu, giới hạn âm thanh/file:// và cách đưa lên hosting tĩnh.
- `CONTENT_AUDIT.md`: bảng kiểm kê 24 tuần/72 bài, số từ duy nhất, số câu hỏi, các vấn đề nội dung đã xử lý và giới hạn còn lại.
- `TEST_REPORT.md`: kết quả theo AC01–AC20; chỉ ghi PASS khi đã có bằng chứng thực thi tương ứng; phần chưa chạy ghi NOT RUN.
- Script kiểm tra bổ sung nếu cần để tái chạy kiểm kê dữ liệu/kiểm tra logic; không tạo phụ thuộc bắt buộc cho người học.

Mục tiêu bàn giao là một công cụ dùng được để bắt đầu học ngay, có nội dung và cơ chế ôn xuyên suốt lộ trình.
