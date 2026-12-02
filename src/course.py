"""Học liệu tự biên soạn. Mỗi khối: tên, từ, giảng giải, hội thoại, vận dụng.
Pinyin ghi thanh gốc; biến điệu giải thích riêng trong bài phát âm.
"""
WEEKS = [
('Làm quen tiếng Trung','Nói 3–5 câu giới thiệu khi có chuẩn bị'),
('Đặt nền phát âm','Tự nói lại đoạn giới thiệu và đối chiếu âm'),
('Gặp gỡ và làm quen','Thực hiện 5 cặp hỏi đáp cá nhân'),
('Gia đình của tôi','Giới thiệu gia đình khoảng một phút'),
('Công việc và học tập','Hỏi đáp về nơi làm việc, học tập'),
('Những điều quanh mình','Giới thiệu bản thân và trả lời câu hỏi quen thuộc'),
('Ngày giờ và lịch hẹn','Hỏi và nói ngày giờ'),
('Một ngày thường nhật','Kể lịch một ngày bằng 6–8 câu'),
('Ăn uống','Gọi món và xác nhận yêu cầu'),
('Giá cả và thanh toán','Mua đồ và gọi món khoảng hai phút'),
('Mua sắm quần áo','Trao đổi 6–8 lượt khi mua hàng'),
('Vị trí và hỏi đường','Hỏi đường bằng câu ngắn'),
('Đi lại và khả năng','Chọn phương tiện, hỏi điều được phép'),
('Hẹn gặp và xác nhận','Hoàn thành tình huống đi lại 6–8 lượt'),
('Sở thích và lời mời','Nói về sở thích và rủ bạn tham gia'),
('Thời tiết và lựa chọn','Giải thích một lựa chọn đơn giản'),
('Cơ thể và cảm giác','Diễn đạt tình trạng không khỏe, nhờ giúp'),
('Kể chuyện đã qua','Nói 2–3 phút và đọc đoạn ngắn'),
('Nối câu thành đoạn','Nối 8–10 câu và tìm thông tin chính'),
('Kế hoạch và tin nhắn','Viết lời hẹn, thay đổi và xác nhận'),
('Đọc trong đời sống','Tìm giá, giờ, địa điểm trong văn bản'),
('Nghe có mục đích','Ghi nhận thông tin và chọn hành động'),
('Kết nối kiến thức','Chuẩn bị hội thoại 3–5 phút'),
('Hồ sơ cuối khóa','Tự đánh giá bài nói, bài viết và lập kế hoạch tiếp')
]

# Từ: chữ Hán | pinyin | nghĩa. Hội thoại: chữ Hán | pinyin | nghĩa.
RAW = r'''
Pinyin là gì, âm tiết và lời chào
你好|nǐ hǎo|xin chào;你|nǐ|bạn;好|hǎo|tốt, khỏe;我|wǒ|tôi;很|hěn|rất;也|yě|cũng;谢谢|xièxie|cảm ơn;再见|zàijiàn|tạm biệt
Pinyin là cách ghi âm tiếng Trung bằng chữ cái Latinh, không phải bản dịch. Một âm tiết thường có âm đầu, âm cuối và thanh điệu; ví dụ nǐ gồm n + i + thanh 3. Nhìn chữ 你, đọc nǐ và gắn với nghĩa “bạn”. Trong câu 我很好, 很 nối chủ ngữ với tính từ; thường không nhấn mạnh mức “rất”. Lời chào 你好 ghi thanh gốc nǐ hǎo; khi nói liền, thanh 3 đầu thường chuyển gần thanh 2. Hãy đọc từng cụm ngắn trước, chưa cần học thuộc quy tắc ngữ pháp.
你好！|Nǐ hǎo!|Xin chào!
你好！我很好。|Nǐ hǎo! Wǒ hěn hǎo.|Xin chào! Tôi khỏe.
我也很好，谢谢！|Wǒ yě hěn hǎo, xièxie!|Tôi cũng khỏe, cảm ơn!
再见！|Zàijiàn!|Tạm biệt!
Chào một người, nói mình khỏe rồi cảm ơn và tạm biệt. Đọc chậm 3 lần, tự đối chiếu nǐ và hǎo.
---
Bốn thanh, thanh nhẹ và số 0–10
零|líng|số không;一|yī|một;二|èr|hai;三|sān|ba;四|sì|bốn;五|wǔ|năm;六|liù|sáu;七|qī|bảy;八|bā|tám;九|jiǔ|chín;十|shí|mười;吗|ma|trợ từ hỏi có/không
Thanh 1 cao ngang; thanh 2 đi lên; thanh 3 thấp, có thể xuống–lên khi đọc riêng; thanh 4 đi xuống nhanh. Trong lời nói, thanh 3 thường chỉ thấp, không luôn đọc trọn đường cong. Thanh nhẹ ngắn, nhẹ và tùy âm trước, như ma trong 你好吗. Đọc dãy số theo nhóm rồi đổi thứ tự; đừng dùng cao độ tiếng Việt làm chuẩn tuyệt đối. 一 ở đây đọc riêng là yī; quy tắc biến điệu sẽ học ở tuần 2. Các dãy số dưới là lượt luyện đọc, không phải hội thoại hỏi thông tin.
零，一，二，三。|Líng, yī, èr, sān.|Không, một, hai, ba.
四，五，六。|Sì, wǔ, liù.|Bốn, năm, sáu.
七，八，九，十。|Qī, bā, jiǔ, shí.|Bảy, tám, chín, mười.
你好吗？|Nǐ hǎo ma?|Bạn khỏe không?
我很好，谢谢。|Wǒ hěn hǎo, xièxie.|Tôi khỏe, cảm ơn.
Đọc các số từ 0 đến 10 rồi tự đảo thứ tự. Tự so sánh độ dài của ma với hǎo; không tự chấm phát âm bằng hình thanh điệu.
---
Tên, quốc tịch và giới thiệu ngắn
叫|jiào|tên là, gọi;是|shì|là;越南|Yuènán|Việt Nam;人|rén|người;中国|Zhōngguó|Trung Quốc;名字|míngzi|tên;什么|shénme|gì;呢|ne|còn… thì sao
Giới thiệu tên bằng 我叫…; giới thiệu quốc tịch bằng 我是…人. 叫 và 是 có vai trò khác nhau: nói 我叫安, không dùng 我是叫安. 什么 đứng tại vị trí thông tin cần hỏi trong 你叫什么名字. 呢 giúp hỏi lại ngắn khi ngữ cảnh đã rõ. Tên riêng 安 (Ān, An) và 林 (Lín, Lâm) dùng trong bài là tên mẫu; không cần thêm vào lịch ôn.
你好！我叫安。你叫什么名字？|Nǐ hǎo! Wǒ jiào Ān. Nǐ jiào shénme míngzi?|Xin chào! Tôi tên An. Bạn tên gì?
我叫林。你是越南人吗？|Wǒ jiào Lín. Nǐ shì Yuènán rén ma?|Tôi tên Lâm. Bạn là người Việt Nam à?
我是越南人。你呢？|Wǒ shì Yuènán rén. Nǐ ne?|Tôi là người Việt Nam. Còn bạn?
我是中国人。|Wǒ shì Zhōngguó rén.|Tôi là người Trung Quốc.
Thay 安 bằng tên mình. Nói lời chào, tên, quốc tịch và hỏi lại người đối thoại; tự kiểm tra dùng đúng 叫 và 是.
---
Âm đầu và âm cuối
爸爸|bàba|bố;妈妈|māma|mẹ;不|bù|không;怕|pà|sợ;忙|máng|bận;吗|ma|trợ từ hỏi có/không;八|bā|tám;你|nǐ|bạn
Âm đầu mở âm tiết; âm cuối là phần còn lại trước khi thêm thanh. b/p, d/t, g/k khác nhau chủ yếu ở bật hơi: p, t, k bật hơi mạnh hơn; không đồng nhất b với âm b tiếng Việt. Đặt tờ giấy trước miệng để tự quan sát luồng hơi, không coi đó là phép chấm âm. m/n là âm mũi; -n và -ng kết thúc khác vị trí lưỡi. Dùng bā/pà và mā/máng để so sánh, giữ thanh ổn định trước khi tăng tốc. 爸爸, 妈妈 có âm tiết sau thanh nhẹ.
妈妈，你好吗？|Māma, nǐ hǎo ma?|Mẹ ơi, mẹ khỏe không?
我很好。爸爸忙吗？|Wǒ hěn hǎo. Bàba máng ma?|Mẹ khỏe. Bố có bận không?
爸爸不忙。|Bàba bù máng.|Bố không bận.
我不怕。八，八，八。|Wǒ bù pà. Bā, bā, bā.|Con không sợ. Tám, tám, tám. (Lượt luyện âm.)
Đọc bā/pà rồi mā/máng, sau đó đọc hội thoại. Tự ghi lại cặp âm khó bằng công cụ riêng nếu muốn.
---
j/q/x, zh/ch/sh, z/c/s và ü
女|nǚ|nữ;绿|lǜ|xanh lá;去|qù|đi;七|qī|bảy;十|shí|mười;四|sì|bốn;吃|chī|ăn;字|zì|chữ;句子|jùzi|câu;学|xué|học
j/q/x đặt phần trước mặt lưỡi gần ngạc cứng; q bật hơi hơn j. z/c/s và zh/ch/sh khác vị trí lưỡi; c và ch có bật hơi. Với ü, giữ lưỡi gần tư thế i rồi tròn môi; nǚ và lǜ giữ dấu hai chấm. Sau j/q/x, ü viết thành u: qù, xué vẫn có âm ü; không suy ra đó là âm u trong bù. Các cụm ở hai lượt cuối dùng để đối chiếu âm, không phải câu giao tiếp.
你去吗？|Nǐ qù ma?|Bạn đi không?
我不去。你吃吗？|Wǒ bù qù. Nǐ chī ma?|Tôi không đi. Bạn ăn không?
我学字，也学句子。|Wǒ xué zì, yě xué jùzi.|Tôi học chữ, cũng học câu.
女，绿；七，十，四。|Nǚ, lǜ; qī, shí, sì.|Nữ, xanh lá; bảy, mười, bốn. (Đối chiếu âm.)
Đối chiếu qī/chī, shí/sì và nǚ/lǜ. Viết lại qù và xué, giải thích vì sao chữ u ở đó biểu thị âm ü.
---
Nghe thanh và biến điệu nhập môn
一个|yī gè|một cái, một người;一天|yī tiān|một ngày;不是|bù shì|không phải;对|duì|đúng;对不起|duìbuqǐ|xin lỗi;没关系|méi guānxi|không sao;请|qǐng|mời, xin;说|shuō|nói
Giữ thanh gốc trong pinyin từ điển. Khi nói, 一 thường thành yí trước thanh 4 (一个), thành yì trước thanh 1/2/3 (一天); đọc số riêng vẫn yī. 不 thành bú trước thanh 4 (不是), các vị trí khác thường bù. Hai thanh 3 liền nhau: thanh đầu thường thành thanh 2 như 你好; chuỗi dài phải theo nhóm nghĩa. Thanh nhẹ không có một cao độ cố định. 没关系 là lời đáp lịch sự; chưa dùng để suy rộng mọi cách dùng 没.
对不起！|Duìbuqǐ!|Xin lỗi!
没关系。请说。|Méi guānxi. Qǐng shuō.|Không sao. Mời bạn nói.
“一个”，“一天”，“不是”。|“Yī gè”, “yī tiān”, “bù shì”.|“Một cái”, “một ngày”, “không phải”. (Luyện biến điệu.)
对！你好！|Duì! Nǐ hǎo!|Đúng rồi! Xin chào!
Đọc ba cụm và ghi chú cách đọc liền: yí gè, yì tiān, bú shì. Tự nói lại đoạn giới thiệu tuần 1.
---
Tên và cách xưng hô
您|nín|ngài, bạn (kính trọng);先生|xiānsheng|ông, anh (xưng hô);女士|nǚshì|bà, cô (xưng hô);老师|lǎoshī|giáo viên;同学|tóngxué|bạn học;姓|xìng|mang họ;贵姓|guìxìng|quý tính;认识|rènshi|quen biết;高兴|gāoxìng|vui
您 là cách xưng hô kính trọng; 你 thông dụng giữa người ngang hàng. Họ đặt trước chức danh: 林老师 là thầy/cô Lâm. Hỏi họ lịch sự dùng 您贵姓, đáp 我姓…; không tự nói 我贵姓. 认识 nói về biết một người, khác học kiến thức. 很高兴认识你 là lời xã giao khi gặp lần đầu. Họ 王 (Wáng, Vương), 李 (Lǐ, Lý) trong ví dụ là tên riêng.
老师，您好！您贵姓？|Lǎoshī, nín hǎo! Nín guìxìng?|Chào thầy/cô! Thầy/cô họ gì ạ?
我姓王。你呢？|Wǒ xìng Wáng. Nǐ ne?|Tôi họ Vương. Còn bạn?
我姓李。这是林先生，那是林女士。|Wǒ xìng Lǐ. Zhè shì Lín xiānsheng, nà shì Lín nǚshì.|Tôi họ Lý. Đây là ông Lâm, kia là bà Lâm.
很高兴认识你，同学！|Hěn gāoxìng rènshi nǐ, tóngxué!|Rất vui được biết bạn, bạn học!
Tạo hai lượt chào: một với bạn học và một với giáo viên. Từ phụ trợ: 这 zhè = đây; 那 nà = kia, sẽ học kỹ ở tuần 6.
---
Quốc tịch và ngôn ngữ
汉语|Hànyǔ|tiếng Hán;中文|Zhōngwén|tiếng Trung;越南语|Yuènányǔ|tiếng Việt;英语|Yīngyǔ|tiếng Anh;日本|Rìběn|Nhật Bản;韩国|Hánguó|Hàn Quốc;美国|Měiguó|Mỹ;朋友|péngyou|bạn bè;都|dōu|đều
Tên quốc gia + 人 chỉ người nước đó; tên ngôn ngữ thường có 语. 汉语 và 中文 đều có thể chỉ tiếng Trung trong bối cảnh học ngôn ngữ, không cần coi chúng đối lập tuyệt đối. 都 đặt trước động từ khi nói “đều”; 也 thường đứng trước động từ, không đặt cuối câu như “cũng” trong một số cách nói tiếng Việt. Ghép lại cấu trúc đã học: 我是…人，我学…。
你学汉语吗？|Nǐ xué Hànyǔ ma?|Bạn học tiếng Hán không?
我学中文，也学英语。你呢？|Wǒ xué Zhōngwén, yě xué Yīngyǔ. Nǐ ne?|Tôi học tiếng Trung và tiếng Anh. Còn bạn?
我学越南语。我的朋友是日本人、韩国人和美国人。|Wǒ xué Yuènányǔ. Wǒ de péngyou shì Rìběn rén, Hánguó rén hé Měiguó rén.|Tôi học tiếng Việt. Các bạn của tôi là người Nhật, Hàn và Mỹ.
我们都学中文。|Wǒmen dōu xué Zhōngwén.|Chúng tôi đều học tiếng Trung.
Giới thiệu quốc tịch và ngôn ngữ mình học. Chú giải: 的 de = của; 和 hé = và; 我们 wǒmen = chúng tôi, sẽ ôn ở tuần 4.
---
Hỏi đáp về người khác
谁|shéi|ai;他|tā|anh ấy;她|tā|cô ấy;这|zhè|đây, này;那|nà|kia, đó;学生|xuésheng|học sinh, sinh viên;同事|tóngshì|đồng nghiệp;哪|nǎ|nào;也|yě|cũng
谁 hỏi người, 什么 hỏi sự vật hoặc tên; từ hỏi giữ ở vị trí câu trả lời, không kéo lên đầu như mọi câu tiếng Việt. 他 và 她 cùng đọc tā nhưng viết khác nhau. Câu có từ hỏi thường không thêm 吗: 他是谁 là đủ. 哪国人 hỏi quốc tịch; 是 nối hai danh ngữ, không đặt trước mọi tính từ.
这是谁？|Zhè shì shéi?|Đây là ai?
他是我的同事，也是学生。|Tā shì wǒ de tóngshì, yě shì xuésheng.|Anh ấy là đồng nghiệp của tôi, cũng là sinh viên.
那是你的朋友吗？她是哪国人？|Nà shì nǐ de péngyou ma? Tā shì nǎ guó rén?|Kia là bạn của bạn à? Cô ấy là người nước nào?
她是越南人。|Tā shì Yuènán rén.|Cô ấy là người Việt Nam.
Tạo 5 cặp hỏi đáp: ai, tên gì, quốc tịch, có phải sinh viên không, học tiếng gì. Chú giải: 国 guó = nước, dùng trong 哪国人.
---
Thành viên gia đình
家|jiā|nhà, gia đình;哥哥|gēge|anh trai;姐姐|jiějie|chị gái;弟弟|dìdi|em trai;妹妹|mèimei|em gái;儿子|érzi|con trai;女儿|nǚ'ér|con gái;和|hé|và;的|de|của;我们|wǒmen|chúng tôi
的 nối người sở hữu với danh từ: 我的家. Với quan hệ thân thuộc, có thể lược 的 như 我妈妈. 和 nối danh từ, không dùng để nối mọi câu như “và”. Chọn đúng quan hệ theo tuổi và giới; 哥哥/弟弟 đều là anh em trai nhưng khác lớn/nhỏ. Chưa cần giới thiệu cả gia đình thật; có thể dùng gia đình giả định để luyện.
这是我的家。|Zhè shì wǒ de jiā.|Đây là nhà tôi.
这是你的哥哥和姐姐吗？|Zhè shì nǐ de gēge hé jiějie ma?|Đây là anh trai và chị gái của bạn à?
是。这是我的弟弟和妹妹。|Shì. Zhè shì wǒ de dìdi hé mèimei.|Đúng. Đây là em trai và em gái tôi.
我们是爸爸的儿子和女儿。|Wǒmen shì bàba de érzi hé nǚ'ér.|Chúng tôi là con trai và con gái của bố.
Vẽ sơ đồ gia đình, nói 4 quan hệ với 的 rồi thử bỏ 的 trong 我妈妈. Không dùng 和 thay cho dấu kết thúc câu.
---
Tuổi và số đếm đến 100
岁|suì|tuổi;几|jǐ|mấy, bao nhiêu (ít);多大|duō dà|bao nhiêu tuổi;个|gè|lượng từ thông dụng;两|liǎng|hai (trước lượng từ);百|bǎi|trăm;有|yǒu|có;口|kǒu|lượng từ đếm người trong nhà;今年|jīnnián|năm nay;二十|èrshí|hai mươi
Số 11 là 十一, 21 là 二十一; 100 là 一百. Nói tuổi theo người + số + 岁, không thêm 是. 几岁 thường hỏi trẻ nhỏ; 多大 dùng rộng hơn cho tuổi. Trước lượng từ thường dùng 两个, không 二个; khi đọc số 22 vẫn 二十二. 家有几口人 là cách hỏi số thành viên gia đình; 个 cũng dùng để đếm người trong nhiều ngữ cảnh.
你今年多大？|Nǐ jīnnián duō dà?|Năm nay bạn bao nhiêu tuổi?
我二十岁。你妹妹几岁？|Wǒ èrshí suì. Nǐ mèimei jǐ suì?|Tôi hai mươi tuổi. Em gái bạn mấy tuổi?
她六岁。我家有四口人，有两个女儿。|Tā liù suì. Wǒ jiā yǒu sì kǒu rén, yǒu liǎng gè nǚ'ér.|Em ấy sáu tuổi. Nhà tôi có bốn người, có hai con gái.
一百，九十九，二十二。|Yī bǎi, jiǔshíjiǔ, èrshí'èr.|Một trăm, chín mươi chín, hai mươi hai. (Luyện số.)
Nói tuổi của ba người và số người trong nhà. Đọc 12/20/22/99/100; chú ý khác biệt 二 với 两.
---
Giới thiệu gia đình
照片|zhàopiàn|ảnh;爷爷|yéye|ông nội;奶奶|nǎinai|bà nội;外公|wàigōng|ông ngoại;外婆|wàipó|bà ngoại;孩子|háizi|trẻ em, con;爱|ài|yêu;一起|yīqǐ|cùng nhau;住|zhù|ở, cư trú
Kể gia đình theo thứ tự: số người → quan hệ → tuổi → nơi ở. 爷爷/奶奶 là bên nội; 外公/外婆 là bên ngoại trong cách gọi được dạy ở đây, có biến thể vùng miền. 住 nói cư trú, không thay cho mọi nghĩa “ở”. 一起 đứng trước động từ trong 一起住. Dùng câu ngắn rõ trước, rồi nối thêm thông tin đã biết.
这是我家的照片。|Zhè shì wǒ jiā de zhàopiàn.|Đây là ảnh gia đình tôi.
这是爷爷和奶奶，那是外公和外婆。|Zhè shì yéye hé nǎinai, nà shì wàigōng hé wàipó.|Đây là ông bà nội, kia là ông bà ngoại.
孩子和谁一起住？|Háizi hé shéi yīqǐ zhù?|Các con ở cùng ai?
孩子和爸爸妈妈一起住。我爱我的家。|Háizi hé bàba māma yīqǐ zhù. Wǒ ài wǒ de jiā.|Các con ở cùng bố mẹ. Tôi yêu gia đình mình.
Nói khoảng một phút về một gia đình: 5–7 câu, có quan hệ, tuổi và nơi ở. Nếu dùng thông tin giả định, vẫn giữ quan hệ nhất quán.
---
Nghề nghiệp
工作|gōngzuò|làm việc, công việc;做|zuò|làm;医生|yīshēng|bác sĩ;护士|hùshi|y tá;司机|sījī|tài xế;工程师|gōngchéngshī|kỹ sư;服务员|fúwùyuán|nhân viên phục vụ;经理|jīnglǐ|quản lý;职业|zhíyè|nghề nghiệp
Hỏi nghề bằng 你做什么工作; đáp 我是医生 hoặc 我做…工作. 是 nối người với nghề; 做 nhấn việc làm. Không dịch máy móc “làm bác sĩ” thành mọi câu đều dùng 做. 职业 là nghề nghiệp như một loại thông tin; 工作 có thể là việc cụ thể hoặc động từ. Luyện một câu của mình và một câu về người thân.
你的职业是什么？|Nǐ de zhíyè shì shénme?|Nghề nghiệp của bạn là gì?
我是工程师。你做什么工作？|Wǒ shì gōngchéngshī. Nǐ zuò shénme gōngzuò?|Tôi là kỹ sư. Bạn làm công việc gì?
我是护士。爸爸是医生，妈妈是经理。|Wǒ shì hùshi. Bàba shì yīshēng, māma shì jīnglǐ.|Tôi là y tá. Bố là bác sĩ, mẹ là quản lý.
我的哥哥是司机，姐姐是服务员。|Wǒ de gēge shì sījī, jiějie shì fúwùyuán.|Anh tôi là tài xế, chị tôi là nhân viên phục vụ.
Đóng hai vai hỏi nghề; thay ít nhất ba nghề và giữ đúng cấu trúc 是 + nghề.
---
Nơi làm việc và học tập
在|zài|ở, tại;公司|gōngsī|công ty;学校|xuéxiào|trường học;医院|yīyuàn|bệnh viện;大学|dàxué|đại học;办公室|bàngōngshì|văn phòng;学习|xuéxí|học tập;上班|shàngbān|đi làm, làm việc theo ca;教室|jiàoshì|phòng học;图书馆|túshūguǎn|thư viện
在 + địa điểm đặt trước hành động: 我在公司工作. Khi chỉ nói vị trí, dùng 我在公司; không thêm 是. 学习 thường dùng cho hoạt động học; 上班 nhấn việc đi làm hoặc đang trong giờ làm. Địa điểm có thể là trường, bệnh viện, văn phòng; chọn đúng nơi theo ngữ cảnh thay vì chỉ ghép từ.
你在公司上班吗？|Nǐ zài gōngsī shàngbān ma?|Bạn làm ở công ty à?
不，我在医院工作。你呢？|Bù, wǒ zài yīyuàn gōngzuò. Nǐ ne?|Không, tôi làm ở bệnh viện. Còn bạn?
我在大学学习，也在图书馆学习。|Wǒ zài dàxué xuéxí, yě zài túshūguǎn xuéxí.|Tôi học ở đại học, cũng học ở thư viện.
老师在办公室，学生在学校的教室。|Lǎoshī zài bàngōngshì, xuésheng zài xuéxiào de jiàoshì.|Giáo viên ở văn phòng, học sinh ở phòng học của trường.
Nói ba câu với 在: một câu chỉ vị trí, hai câu địa điểm + hành động. Kiểm tra không đặt địa điểm sau 工作 theo thói quen tiếng Việt.
---
Hỏi người khác làm gì
什么工作|shénme gōngzuò|công việc gì;每天|měitiān|mỗi ngày;教|jiāo|dạy;帮助|bāngzhù|giúp đỡ;客人|kèrén|khách;学生们|xuéshengmen|các học sinh;同事们|tóngshìmen|các đồng nghiệp;认真|rènzhēn|nghiêm túc, chăm chú;累|lèi|mệt
Hỏi thông tin theo từng bước: nghề → nơi → việc thường làm. 教 đọc jiāo khi nghĩa “dạy”. 们 có thể đánh dấu số nhiều người nhưng không đặt sau số + lượng từ. 认真 trước động từ mô tả cách làm; 很累 nói trạng thái. Tránh hỏi dồn nhiều câu dài; nghe câu đáp rồi hỏi tiếp.
你做什么工作？每天累吗？|Nǐ zuò shénme gōngzuò? Měitiān lèi ma?|Bạn làm công việc gì? Mỗi ngày có mệt không?
我是老师，我教汉语。学生们认真学习。|Wǒ shì lǎoshī, wǒ jiāo Hànyǔ. Xuéshengmen rènzhēn xuéxí.|Tôi là giáo viên, tôi dạy tiếng Hán. Các học sinh học chăm chú.
我的同事们帮助客人。|Wǒ de tóngshìmen bāngzhù kèrén.|Các đồng nghiệp của tôi giúp khách.
我也帮助学生。我很累，也很高兴。|Wǒ yě bāngzhù xuésheng. Wǒ hěn lèi, yě hěn gāoxìng.|Tôi cũng giúp học sinh. Tôi mệt nhưng cũng vui.
Phỏng vấn giả định một người về nghề, nơi làm và hoạt động mỗi ngày; viết 4 câu tóm tắt.
---
Những đồ vật quen thuộc
书|shū|sách;本|běn|lượng từ cho sách;笔|bǐ|bút;手机|shǒujī|điện thoại di động;电脑|diànnǎo|máy tính;桌子|zhuōzi|bàn;椅子|yǐzi|ghế;包|bāo|túi;杯子|bēizi|cốc;钥匙|yàoshi|chìa khóa
这/那 chỉ vật gần/xa trong ngữ cảnh. Đếm sách dùng 本: 一本书; 个 là lượng từ thông dụng cho nhiều vật nhưng không thay được mọi lượng từ. Đồ vật không có giống ngữ pháp. Dùng câu 这是… để nhận diện, rồi tách câu nói vị trí bằng 在; chưa cần nhồi mọi thông tin vào một câu.
这是什么？|Zhè shì shénme?|Đây là gì?
这是一本书，那是笔和手机。|Zhè shì yī běn shū, nà shì bǐ hé shǒujī.|Đây là một cuốn sách, kia là bút và điện thoại.
电脑在桌子上，包在椅子上。|Diànnǎo zài zhuōzi shang, bāo zài yǐzi shang.|Máy tính ở trên bàn, túi ở trên ghế.
杯子和钥匙也在桌子上。|Bēizi hé yàoshi yě zài zhuōzi shang.|Cốc và chìa khóa cũng ở trên bàn.
Chỉ 5 vật quanh mình và nói 这是…. Chú giải: 上 shang = trên, từ chỉ vị trí, sẽ hệ thống hóa ở tuần 12.
---
Có và không có
没有|méiyǒu|không có;钱|qián|tiền;时间|shíjiān|thời gian;问题|wèntí|câu hỏi, vấn đề;水|shuǐ|nước;车|chē|xe;自行车|zìxíngchē|xe đạp;但是|dànshì|nhưng;还|hái|còn, vẫn;只|zhǐ|chỉ
有 biểu thị có; phủ định dùng 没有, không dùng 不有. 不 phủ định thói quen hoặc nhận định như 不是, 不去. 在 chỉ vị trí, 有 chỉ sự tồn tại/sở hữu trong các câu này. 但是 nối ý tương phản; 只 giới hạn số lượng. Đừng suy từ 没有 sang một quy tắc “mọi phủ định quá khứ” ở giai đoạn này.
你有车吗？|Nǐ yǒu chē ma?|Bạn có xe không?
我没有车，但是有自行车。|Wǒ méiyǒu chē, dànshì yǒu zìxíngchē.|Tôi không có ô tô, nhưng có xe đạp.
你还有问题吗？有水吗？|Nǐ hái yǒu wèntí ma? Yǒu shuǐ ma?|Bạn còn câu hỏi không? Có nước không?
我有水，只有十块钱，没有时间。|Wǒ yǒu shuǐ, zhǐ yǒu shí kuài qián, méiyǒu shíjiān.|Tôi có nước, chỉ có mười tệ, không có thời gian.
Viết 3 cặp có/không có. Chú giải: 块 kuài là đơn vị tiền khẩu ngữ, sẽ học ở tuần 10; 车 trong lượt đáp này chỉ ô tô theo ngữ cảnh.
---
Ôn bản thân, gia đình và công việc
介绍|jièshào|giới thiệu;自己|zìjǐ|bản thân;现在|xiànzài|bây giờ;这里|zhèlǐ|ở đây;那里|nàlǐ|ở đó;生活|shēnghuó|sống, cuộc sống;小|xiǎo|nhỏ;大|dà|lớn;可以|kěyǐ|có thể, được phép
Một phần giới thiệu dễ theo dõi có ba đoạn ý: mình là ai, gia đình thế nào, đang làm/học ở đâu. 现在 đánh dấu tình hình hiện tại; 这里/那里 thay địa điểm đã biết. Dùng 大/小 với 很 khi miêu tả trung tính; không cần 是 trước tính từ. 可以 ở đây là lời mời/cho phép trong câu 可以介绍自己吗; sẽ phân biệt khả năng ở tuần 13.
你可以介绍自己吗？|Nǐ kěyǐ jièshào zìjǐ ma?|Bạn có thể giới thiệu bản thân không?
我叫安，是越南人，现在在这里学习。|Wǒ jiào Ān, shì Yuènán rén, xiànzài zài zhèlǐ xuéxí.|Tôi tên An, là người Việt, hiện học ở đây.
我家不大，妹妹很小。爸爸在那里工作。|Wǒ jiā bù dà, mèimei hěn xiǎo. Bàba zài nàlǐ gōngzuò.|Nhà tôi không lớn, em gái còn nhỏ. Bố làm ở đó.
我们一起生活。很高兴认识你！|Wǒmen yīqǐ shēnghuó. Hěn gāoxìng rènshi nǐ!|Chúng tôi sống cùng nhau. Rất vui được biết bạn!
Nói khoảng một phút không nhìn bản dịch. Sau đó tự đặt và trả lời 10 câu hỏi đã học; đánh dấu chỗ còn ngập ngừng.
---
Thứ, ngày và tháng
今天|jīntiān|hôm nay;明天|míngtiān|ngày mai;昨天|zuótiān|hôm qua;星期|xīngqī|thứ, tuần;星期天|xīngqītiān|chủ nhật;年|nián|năm;月|yuè|tháng;号|hào|ngày (khẩu ngữ);生日|shēngrì|sinh nhật;几号|jǐ hào|ngày mấy
Ngày theo thứ tự lớn đến nhỏ: năm → tháng → ngày. 星期一 đến 星期六 là thứ hai đến thứ bảy; 星期天 là chủ nhật. Hỏi ngày trong tháng bằng 几号; không nhầm với 星期几 hỏi thứ. Đọc năm từng chữ số, như 二零二六年. Học lịch theo thông tin thực tế của mình, không cố định theo ngày phát hành ứng dụng.
今天是几月几号，星期几？|Jīntiān shì jǐ yuè jǐ hào, xīngqī jǐ?|Hôm nay tháng mấy ngày mấy, thứ mấy?
今天是六月一号，星期一。|Jīntiān shì liù yuè yī hào, xīngqīyī.|Hôm nay là ngày 1 tháng 6, thứ hai. (Lịch giả định.)
昨天是星期天。明天是我的生日。|Zuótiān shì xīngqītiān. Míngtiān shì wǒ de shēngrì.|Hôm qua là chủ nhật. Ngày mai là sinh nhật tôi.
今年是二零二六年。|Jīnnián shì èr líng èr liù nián.|Năm nay là năm 2026. (Năm trong tình huống mẫu.)
Nói ngày hôm nay thật và sinh nhật; ghi rõ đây là ngày của bạn, không sao chép lịch giả định trong hội thoại.
---
Giờ và thời điểm
点|diǎn|giờ;分|fēn|phút;半|bàn|rưỡi;刻|kè|một phần tư giờ;早上|zǎoshang|buổi sáng sớm;上午|shàngwǔ|buổi sáng;中午|zhōngwǔ|buổi trưa;下午|xiàwǔ|buổi chiều;晚上|wǎnshang|buổi tối;几点|jǐ diǎn|mấy giờ
Nói giờ + 点 + phút; giờ hai thường 两点. 半 là 30 phút, 一刻 là 15 phút. Thêm buổi để rõ sáng/chiều: 下午三点半. Thời gian đặt trước hành động, có thể trước hoặc sau chủ ngữ. 分 ở đây là phút, chưa phải đơn vị tiền lẻ. Không dùng 是 giữa chủ ngữ và mọi cụm thời gian có động từ.
现在几点？|Xiànzài jǐ diǎn?|Bây giờ mấy giờ?
现在上午九点十分。|Xiànzài shàngwǔ jiǔ diǎn shí fēn.|Bây giờ là 9 giờ 10 sáng.
早上七点学习，中午十二点吃，下午两点半上班。|Zǎoshang qī diǎn xuéxí, zhōngwǔ shí'èr diǎn chī, xiàwǔ liǎng diǎn bàn shàngbān.|Sáng sớm 7 giờ học, trưa 12 giờ ăn, chiều 2 giờ rưỡi đi làm.
晚上八点一刻，你忙吗？|Wǎnshang bā diǎn yī kè, nǐ máng ma?|Tối 8 giờ 15, bạn có bận không?
Đọc 7:15, 12:30, 14:10, 20:45. Viết 3 câu thời gian + hành động, luôn xác định rõ buổi.
---
Lịch hẹn đơn giản
见面|jiànmiàn|gặp mặt;时候|shíhou|lúc, thời điểm;什么时候|shénme shíhou|khi nào;有空|yǒu kòng|rảnh;等|děng|đợi;分钟|fēnzhōng|phút (khoảng thời gian);开始|kāishǐ|bắt đầu;结束|jiéshù|kết thúc;课|kè|buổi học, tiết học;吧|ba|trợ từ gợi ý
Hẹn cần ngày, giờ và địa điểm. 什么时候 hỏi thời điểm rộng; 几点 hỏi giờ. 分钟 nói độ dài, khác 点/分 trong đọc đồng hồ: 等十分钟 là đợi 10 phút. 吧 làm lời đề nghị mềm hơn. Dùng 在 trước địa điểm và để thời gian trước hành động; nếu giờ chưa rõ, hỏi lại thay vì tự đoán.
你明天什么时候有空？|Nǐ míngtiān shénme shíhou yǒu kòng?|Ngày mai khi nào bạn rảnh?
下午三点。我们在学校见面吧。|Xiàwǔ sān diǎn. Wǒmen zài xuéxiào jiànmiàn ba.|Ba giờ chiều. Mình gặp ở trường nhé.
课几点开始，几点结束？|Kè jǐ diǎn kāishǐ, jǐ diǎn jiéshù?|Buổi học bắt đầu và kết thúc lúc mấy giờ?
两点开始，三点结束。请等十分钟。|Liǎng diǎn kāishǐ, sān diǎn jiéshù. Qǐng děng shí fēnzhōng.|Bắt đầu lúc hai giờ, kết thúc lúc ba giờ. Xin đợi mười phút.
Tạo lời hẹn đủ ngày/giờ/nơi; đối tác hỏi lại một chi tiết. Kiểm tra phân biệt “mấy giờ” với “bao nhiêu phút”.
---
Buổi sáng và sinh hoạt
起床|qǐchuáng|thức dậy;睡觉|shuìjiào|ngủ;洗脸|xǐ liǎn|rửa mặt;刷牙|shuā yá|đánh răng;早饭|zǎofàn|bữa sáng;吃饭|chī fàn|ăn cơm;喝|hē|uống;牛奶|niúnǎi|sữa bò;鸡蛋|jīdàn|trứng gà;然后|ránhòu|sau đó
Kể nếp sinh hoạt bằng mốc giờ và động từ quen thuộc. 吃饭 là ăn bữa, 喝 dùng đồ uống. 然后 nối hành động tiếp theo; đừng đặt mọi mốc sau động từ như tiếng Việt. 起床 và 睡觉 là hoạt động, không cần thêm 做. Thay giờ theo lịch của mình, giữ mạch buổi sáng đến tối.
你每天几点起床？|Nǐ měitiān jǐ diǎn qǐchuáng?|Mỗi ngày bạn dậy lúc mấy giờ?
我六点起床，洗脸、刷牙，然后吃早饭。|Wǒ liù diǎn qǐchuáng, xǐ liǎn, shuā yá, ránhòu chī zǎofàn.|Tôi dậy lúc sáu giờ, rửa mặt, đánh răng rồi ăn sáng.
我喝牛奶，吃鸡蛋。你几点吃饭？|Wǒ hē niúnǎi, chī jīdàn. Nǐ jǐ diǎn chī fàn?|Tôi uống sữa, ăn trứng. Bạn ăn lúc mấy giờ?
我七点吃早饭，晚上十点睡觉。|Wǒ qī diǎn chī zǎofàn, wǎnshang shí diǎn shuìjiào.|Tôi ăn sáng lúc bảy giờ, tối mười giờ ngủ.
Kể 5 việc buổi sáng theo thứ tự; viết thêm giờ ngủ. Đọc lại và tự tìm câu nào thiếu mốc thời gian.
---
Đi làm, đi học và về nhà
上学|shàngxué|đi học;下班|xiàbān|tan làm;回家|huí jiā|về nhà;出门|chū mén|ra khỏi nhà;走路|zǒu lù|đi bộ;坐|zuò|ngồi, đi bằng phương tiện;公共汽车|gōnggòng qìchē|xe buýt;地铁|dìtiě|tàu điện ngầm;远|yuǎn|xa;近|jìn|gần
去 chỉ đi đến, 回 chỉ trở về nơi quen thuộc. 上班/下班 là đi làm/tan làm; 上学 là đi học. Nói phương tiện bằng 坐 + xe, đi bộ bằng 走路; không dùng 坐 với đi bộ. 远/近 là tính từ: 学校很近. Thứ tự dễ dùng là người + thời gian + cách đi + hành động.
你几点出门上学？|Nǐ jǐ diǎn chū mén shàngxué?|Bạn ra khỏi nhà đi học lúc mấy giờ?
学校很近，我走路去。|Xuéxiào hěn jìn, wǒ zǒu lù qù.|Trường gần, tôi đi bộ đến.
公司很远，我坐公共汽车上班，也坐地铁。|Gōngsī hěn yuǎn, wǒ zuò gōnggòng qìchē shàngbān, yě zuò dìtiě.|Công ty xa, tôi đi xe buýt đi làm, cũng đi tàu điện ngầm.
我下午五点下班，六点回家。|Wǒ xiàwǔ wǔ diǎn xiàbān, liù diǎn huí jiā.|Tôi tan làm lúc năm giờ chiều, sáu giờ về nhà.
Nói cách đi, giờ ra khỏi nhà và giờ về; thay một phương tiện rồi tự kiểm tra động từ 坐.
---
Kể một ngày
先|xiān|trước tiên;再|zài|rồi, sau đó;以后|yǐhòu|sau khi, về sau;以前|yǐqián|trước khi, trước đây;午饭|wǔfàn|bữa trưa;晚饭|wǎnfàn|bữa tối;休息|xiūxi|nghỉ ngơi;洗澡|xǐ zǎo|tắm;做饭|zuò fàn|nấu ăn;通常|tōngcháng|thông thường
先…再… diễn tả thứ tự: trước tiên làm A rồi B. 再 ở đây không phải 在 chỉ địa điểm, dù cùng đọc zài. Động từ + 以后/以前 đặt thành cụm thời gian: 下班以后. Kể một ngày cần trình tự rõ, không nhất thiết lặp 我 ở mọi câu; dùng mốc sáng/trưa/tối để người nghe theo kịp.
你通常几点吃午饭？|Nǐ tōngcháng jǐ diǎn chī wǔfàn?|Bạn thường ăn trưa lúc mấy giờ?
十二点。吃饭以前，我先洗脸，再吃饭。|Shí'èr diǎn. Chī fàn yǐqián, wǒ xiān xǐ liǎn, zài chī fàn.|Mười hai giờ. Trước bữa ăn, tôi rửa mặt trước rồi ăn.
下班以后，我做饭、吃晚饭，然后休息。|Xiàbān yǐhòu, wǒ zuò fàn, chī wǎnfàn, ránhòu xiūxi.|Sau khi tan làm, tôi nấu cơm, ăn tối rồi nghỉ.
我先洗澡，再睡觉。|Wǒ xiān xǐ zǎo, zài shuìjiào.|Tôi tắm trước rồi đi ngủ.
Viết hoặc nói 6–8 câu kể một ngày. Có ít nhất một cặp 先…再… và một cụm 以后; tự so sánh 再 với 在.
---
Đồ ăn và đồ uống
米饭|mǐfàn|cơm;面条|miàntiáo|mì sợi;包子|bāozi|bánh bao;饺子|jiǎozi|sủi cảo;茶|chá|trà;咖啡|kāfēi|cà phê;果汁|guǒzhī|nước trái cây;水果|shuǐguǒ|trái cây;苹果|píngguǒ|táo;菜|cài|món ăn, rau
吃 đi với thức ăn, 喝 đi với đồ uống. 菜 có thể chỉ món ăn hoặc rau, cần nhìn ngữ cảnh; ở hội thoại này là món ăn nói chung. Nêu lựa chọn bằng danh từ cụ thể; chưa cần đánh giá món. Luyện theo nhóm bữa sáng, món chính, đồ uống để nhớ trong tình huống thay vì danh sách rời.
你吃米饭还是面条？|Nǐ chī mǐfàn háishi miàntiáo?|Bạn ăn cơm hay mì?
我吃饺子和包子，也吃菜。|Wǒ chī jiǎozi hé bāozi, yě chī cài.|Tôi ăn sủi cảo và bánh bao, cũng ăn các món khác.
你喝茶、咖啡还是果汁？|Nǐ hē chá, kāfēi háishi guǒzhī?|Bạn uống trà, cà phê hay nước trái cây?
我喝茶。水果有苹果。|Wǒ hē chá. Shuǐguǒ yǒu píngguǒ.|Tôi uống trà. Trái cây có táo.
Chọn một bữa gồm món và đồ uống rồi nói 3 câu. Chú giải: 还是 háishi = hay (câu hỏi lựa chọn), sẽ luyện sâu ở bài C.
---
Gọi món
菜单|càidān|thực đơn;要|yào|muốn, lấy;杯|bēi|ly (lượng từ);碗|wǎn|bát (lượng từ);份|fèn|phần (lượng từ);点菜|diǎn cài|gọi món;请问|qǐngwèn|xin hỏi;热|rè|nóng;冰|bīng|đá, lạnh có đá;汤|tāng|canh, súp
Gọi món theo số + lượng từ + món: 一碗面条, 一杯茶. 要 trong ngữ cảnh gọi món là muốn lấy; thêm 请 để lịch sự. 点菜 là gọi món, khác 点 trong giờ. Xác nhận lại số lượng và nóng/lạnh trước khi kết thúc; 不要… là không lấy thứ đó, khác 没有… là không có.
请问，有菜单吗？我想点菜。|Qǐngwèn, yǒu càidān ma? Wǒ xiǎng diǎn cài.|Xin hỏi, có thực đơn không? Tôi muốn gọi món.
有。你要什么？|Yǒu. Nǐ yào shénme?|Có. Bạn muốn dùng gì?
我要一碗面条、一份饺子和一杯热茶。|Wǒ yào yī wǎn miàntiáo, yī fèn jiǎozi hé yī bēi rè chá.|Tôi lấy một bát mì, một phần sủi cảo và một ly trà nóng.
汤是热的。茶不要冰，对吗？|Tāng shì rè de. Chá bù yào bīng, duì ma?|Canh nóng. Trà không đá, đúng không?
Đóng vai gọi hai món và một đồ uống, xác nhận số lượng. Chú giải: 想 xiǎng = muốn; 热的 = loại nóng, 的 thay danh từ đã rõ; học thêm ở bài sau.
---
Mong muốn và lựa chọn
想|xiǎng|muốn;喜欢|xǐhuan|thích;还是|háishi|hay (câu hỏi lựa chọn);或者|huòzhě|hoặc (câu trần thuật);好吃|hǎochī|ngon (đồ ăn);好喝|hǎohē|ngon (đồ uống);甜|tián|ngọt;辣|là|cay;少|shǎo|ít;糖|táng|đường
想 nói mong muốn, 喜欢 nói sở thích; 要 khi gọi món thường trực tiếp hơn 想. Dùng 还是 trong câu hỏi lựa chọn, 或者 khi nêu các khả năng trong câu kể. 好吃 dùng đồ ăn, 好喝 dùng đồ uống. 少糖 là ít đường, 不要糖 là không đường; hai yêu cầu không giống nhau.
你想喝茶还是咖啡？|Nǐ xiǎng hē chá háishi kāfēi?|Bạn muốn uống trà hay cà phê?
茶或者咖啡都可以。我喜欢甜的，少糖吧。|Chá huòzhě kāfēi dōu kěyǐ. Wǒ xǐhuan tián de, shǎo táng ba.|Trà hoặc cà phê đều được. Tôi thích vị ngọt, ít đường nhé.
这杯茶很好喝。你喜欢辣的菜吗？|Zhè bēi chá hěn hǎohē. Nǐ xǐhuan là de cài ma?|Ly trà này ngon. Bạn thích món cay không?
喜欢！面条很好吃。|Xǐhuan! Miàntiáo hěn hǎochī.|Có! Mì rất ngon.
Hỏi một câu lựa chọn rồi trả lời bằng sở thích và yêu cầu ít đường/không đường. Giải thích vì sao không thêm 吗 sau câu hỏi có 还是.
---
Giá tiền
多少|duōshao|bao nhiêu;多少钱|duōshao qián|bao nhiêu tiền;块|kuài|tệ (khẩu ngữ);元|yuán|nhân dân tệ (đơn vị);毛|máo|hào (một phần mười tệ);角|jiǎo|hào (đơn vị);贵|guì|đắt;便宜|piányi|rẻ;价格|jiàgé|giá;一共|yīgòng|tổng cộng
Hỏi giá bằng 多少钱; đáp số + 块/元. 元、角 là đơn vị viết thường gặp; 块、毛 thông dụng trong nói. 一块五 trong ngữ cảnh giá là 1,5 tệ; cần xác nhận đơn vị khi mơ hồ. 多少 hỏi lượng không xác định, khác 几 thường kỳ vọng số nhỏ. 贵/便宜 là tính từ; dùng 很 hoặc 太 theo ý muốn diễn đạt.
这杯茶多少钱？|Zhè bēi chá duōshao qián?|Ly trà này bao nhiêu tiền?
五块五毛，也就是五元五角。|Wǔ kuài wǔ máo, yě jiù shì wǔ yuán wǔ jiǎo.|Năm tệ năm hào, tức 5,5 tệ.
价格不贵。两杯一共多少？|Jiàgé bù guì. Liǎng bēi yīgòng duōshao?|Giá không đắt. Hai ly tổng cộng bao nhiêu?
十一块，很便宜。|Shíyī kuài, hěn piányi.|Mười một tệ, khá rẻ.
Đọc giá 5,5 / 11 / 20 tệ và hỏi tổng hai món. Chú giải: 也就是 yě jiù shì = tức là; dùng để giải thích đơn vị, không cần ghi nhớ cả cụm.
---
Số lượng và thanh toán
买|mǎi|mua;卖|mài|bán;付钱|fù qián|trả tiền;现金|xiànjīn|tiền mặt;手机支付|shǒujī zhīfù|thanh toán bằng điện thoại;找钱|zhǎo qián|trả tiền thừa;收据|shōujù|biên nhận;公斤|gōngjīn|kilôgam;斤|jīn|cân Trung Quốc (500 g);一半|yībàn|một nửa
Mua hàng cần số lượng, đơn vị và cách trả. 公斤 là 1 kg; 斤 trong bối cảnh Trung Quốc đại lục là 500 g. Hỏi rõ đơn vị trước khi so giá. 买 thanh 3 và 卖 thanh 4 khác nghĩa. 手机支付 là thanh toán bằng điện thoại, không yêu cầu dùng dịch vụ thật trong ứng dụng này. Giữ lời thoại như diễn tập ngôn ngữ.
你买多少苹果？这里卖苹果。|Nǐ mǎi duōshao píngguǒ? Zhèlǐ mài píngguǒ.|Bạn mua bao nhiêu táo? Ở đây bán táo.
买一公斤。半公斤是一斤，是一公斤的一半。|Mǎi yī gōngjīn. Bàn gōngjīn shì yī jīn, shì yī gōngjīn de yībàn.|Mua một kilôgam. Nửa kilôgam là một cân Trung Quốc, bằng một nửa kilôgam.
你用现金付钱，还是手机支付？|Nǐ yòng xiànjīn fù qián, háishi shǒujī zhīfù?|Bạn trả tiền mặt hay bằng điện thoại?
用现金。请找钱，也请给我收据。|Yòng xiànjīn. Qǐng zhǎo qián, yě qǐng gěi wǒ shōujù.|Bằng tiền mặt. Xin trả tiền thừa và cho tôi biên nhận.
Diễn tập mua táo: hỏi giá theo kg, chọn lượng, chọn cách trả. Chú giải: 用 yòng = dùng; 给 gěi = đưa/cho, sẽ gặp lại ở tuần 17.
---
Ôn ăn uống và lịch sinh hoạt
饭店|fàndiàn|nhà hàng;早餐|zǎocān|bữa sáng;午餐|wǔcān|bữa trưa;晚餐|wǎncān|bữa tối;饱|bǎo|no;饿|è|đói;渴|kě|khát;先|xiān|trước tiên;再|zài|rồi, sau đó;一共|yīgòng|tổng cộng
Ghép lịch trong ngày với bữa ăn và giao dịch. 早餐/午餐/晚餐 trang trọng hơn 早饭/午饭/晚饭 trong nhiều ngữ cảnh. 饿/渴 mô tả nhu cầu; 饱 là no. Hãy xác nhận giá và lượng bằng câu ngắn thay vì đọc thuộc cả đoạn. Đây là bài tích hợp: dùng 先…再… và 还是, không thêm cấu trúc dài.
早上吃早餐，中午在饭店吃午餐，晚上吃晚餐。|Zǎoshang chī zǎocān, zhōngwǔ zài fàndiàn chī wǔcān, wǎnshang chī wǎncān.|Sáng ăn bữa sáng, trưa ăn trưa ở nhà hàng, tối ăn tối.
我很饿，也很渴。先喝水，再点菜吧。|Wǒ hěn è, yě hěn kě. Xiān hē shuǐ, zài diǎn cài ba.|Tôi đói và khát. Uống nước trước rồi gọi món nhé.
两碗面条一共多少钱？|Liǎng wǎn miàntiáo yīgòng duōshao qián?|Hai bát mì tổng cộng bao nhiêu tiền?
二十块。谢谢，我很饱。|Èrshí kuài. Xièxie, wǒ hěn bǎo.|Hai mươi tệ. Cảm ơn, tôi no rồi.
Tạo hội thoại khoảng hai phút: hẹn giờ ăn, gọi món, hỏi tổng tiền, thanh toán. Tự kiểm tra cả lịch và số lượng đều nhất quán.
---
Quần áo và màu sắc
衣服|yīfu|quần áo;衬衫|chènshān|áo sơ mi;裤子|kùzi|quần;裙子|qúnzi|váy;鞋|xié|giày;颜色|yánsè|màu sắc;红|hóng|đỏ;蓝|lán|xanh lam;白|bái|trắng;黑|hēi|đen;黄|huáng|vàng;件|jiàn|lượng từ cho áo, món đồ
Màu + 的 + danh từ miêu tả vật: 红的衬衫; cũng thường gặp 红衬衫. 件 đếm áo/quần áo nói chung, 双 sẽ học cho đôi giày. Phân biệt 蓝 xanh lam với 绿 xanh lá đã học. Có thể hỏi 你喜欢什么颜色; đáp màu và món đồ để câu có mục đích rõ.
你喜欢什么颜色的衣服？|Nǐ xǐhuan shénme yánsè de yīfu?|Bạn thích quần áo màu gì?
我喜欢白衬衫和黑裤子。|Wǒ xǐhuan bái chènshān hé hēi kùzi.|Tôi thích áo sơ mi trắng và quần đen.
这件红裙子很好。你要蓝的还是黄的？|Zhè jiàn hóng qúnzi hěn hǎo. Nǐ yào lán de háishi huáng de?|Chiếc váy đỏ này đẹp. Bạn lấy màu xanh lam hay vàng?
我要蓝的，也想买绿鞋。|Wǒ yào lán de, yě xiǎng mǎi lǜ xié.|Tôi lấy màu xanh lam, cũng muốn mua giày xanh lá.
Miêu tả 4 món bằng màu và danh từ; tự kiểm tra 这件 dùng cho áo/váy, không áp dụng máy móc cho mọi vật.
---
Chọn đồ và kích cỡ
这个|zhège|cái này;那个|nàge|cái kia;大小|dàxiǎo|kích cỡ;号|hào|cỡ, số;试|shì|thử;合适|héshì|vừa, phù hợp;长|cháng|dài;短|duǎn|ngắn;双|shuāng|đôi (lượng từ);穿|chuān|mặc, mang
这个/那个 thay danh từ đã rõ; trước áo dùng 这件/那件 phù hợp hơn. 号 trong mua sắm là cỡ, khác ngày tháng. 试 là thử; 可以试吗 xin phép thử. Dùng 长/短 cho chiều dài, 大/小 cho kích cỡ chung. 一双鞋 là một đôi giày; không đồng nhất 双 với 个.
这个和那个，哪个大小合适？|Zhège hé nàge, nǎge dàxiǎo héshì?|Cái này và cái kia, cái nào có kích cỡ phù hợp?
这件太长，那件太短。我可以试吗？|Zhè jiàn tài cháng, nà jiàn tài duǎn. Wǒ kěyǐ shì ma?|Chiếc này dài quá, chiếc kia ngắn quá. Tôi thử được không?
可以。你穿几号的鞋？|Kěyǐ. Nǐ chuān jǐ hào de xié?|Được. Bạn mang giày cỡ mấy?
三十八号。这双很合适。|Sānshíbā hào. Zhè shuāng hěn héshì.|Cỡ 38. Đôi này rất vừa.
Diễn tập hỏi cỡ và xin thử một áo, một đôi giày. Chú giải: 太… = quá…, bài sau thêm 了 thành mẫu đầy đủ 太…了.
---
Mua sắm có yêu cầu
太|tài|quá;了|le|trợ từ (trong 太…了);换|huàn|đổi;别的|biéde|cái khác;新|xīn|mới;旧|jiù|cũ;商店|shāngdiàn|cửa hàng;打折|dǎ zhé|giảm giá;一点儿|yīdiǎnr|một chút;需要|xūyào|cần
太…了 nhấn mức độ quá hoặc rất trong cảm thán; ở đây dùng phàn nàn giá/kích cỡ. 了 trong mẫu này không phải dấu quá khứ. 一点儿 sau tính từ trong 便宜一点儿 là yêu cầu rẻ hơn một chút, không nhầm 有点儿 dùng trước tính từ ở tuần 16. 打折 nói giảm giá; không cần tự tính phần trăm nếu chưa chắc cách ghi.
这家商店的衣服打折吗？|Zhè jiā shāngdiàn de yīfu dǎ zhé ma?|Quần áo ở cửa hàng này có giảm giá không?
打折。你需要什么？|Dǎ zhé. Nǐ xūyào shénme?|Có. Bạn cần gì?
这件太贵了！可以便宜一点儿吗？我想换别的。|Zhè jiàn tài guì le! Kěyǐ piányi yīdiǎnr ma? Wǒ xiǎng huàn biéde.|Chiếc này đắt quá! Rẻ hơn một chút được không? Tôi muốn đổi cái khác.
这是新的，那是旧的。请试这件。|Zhè shì xīn de, nà shì jiù de. Qǐng shì zhè jiàn.|Đây là cái mới, kia là cái cũ. Mời thử chiếc này.
Tạo 6–8 lượt mua hàng: nhu cầu, màu/cỡ, thử, nêu vấn đề, đổi và hỏi giá. Chú giải: 家 jiā ở 这家商店 là lượng từ cho cửa hàng, khác 家 là nhà.
---
Các địa điểm
银行|yínháng|ngân hàng;超市|chāoshì|siêu thị;邮局|yóujú|bưu điện;公园|gōngyuán|công viên;车站|chēzhàn|trạm xe;机场|jīchǎng|sân bay;酒店|jiǔdiàn|khách sạn;洗手间|xǐshǒujiān|nhà vệ sinh;附近|fùjìn|gần đây;地方|dìfang|nơi, chỗ
Hỏi một nơi có tồn tại gần đây bằng 附近有…吗. Hỏi vị trí của nơi đã xác định sẽ dùng …在哪里 ở bài sau. 酒店 trong bài là khách sạn, 饭店 đã học dùng nhà hàng; nghĩa thực tế có thể phụ thuộc tên cơ sở. Giữ địa điểm gắn với một mục đích: rút tiền, mua đồ, đón xe.
附近有银行和邮局吗？|Fùjìn yǒu yínháng hé yóujú ma?|Gần đây có ngân hàng và bưu điện không?
有，也有超市和公园。|Yǒu, yě yǒu chāoshì hé gōngyuán.|Có, cũng có siêu thị và công viên.
这个地方有车站吗？机场有酒店吗？|Zhège dìfang yǒu chēzhàn ma? Jīchǎng yǒu jiǔdiàn ma?|Chỗ này có trạm xe không? Sân bay có khách sạn không?
有。洗手间也在附近。|Yǒu. Xǐshǒujiān yě zài fùjìn.|Có. Nhà vệ sinh cũng ở gần đây.
Vẽ bản đồ 5 địa điểm, hỏi có/không có. Mỗi câu trả lời phải phù hợp với bản đồ tự vẽ.
---
Hỏi vị trí
哪里|nǎlǐ|ở đâu;前面|qiánmiàn|phía trước;后面|hòumiàn|phía sau;左边|zuǒbian|bên trái;右边|yòubian|bên phải;里面|lǐmiàn|bên trong;外面|wàimiàn|bên ngoài;旁边|pángbiān|bên cạnh;对面|duìmiàn|đối diện;中间|zhōngjiān|ở giữa
Nói vị trí bằng A 在 B + từ vị trí. B là mốc: 银行在学校旁边. 左/右 phụ thuộc hướng nhìn, nên nói rõ mốc; không chỉ nói “bên trái” khi người nghe chưa biết đứng đâu. 哪里 hỏi địa điểm, không cần thêm 吗. 里面/外面 dùng cho trong/ngoài một phạm vi.
银行在哪里？|Yínháng zài nǎlǐ?|Ngân hàng ở đâu?
在学校前面，邮局在学校后面。|Zài xuéxiào qiánmiàn, yóujú zài xuéxiào hòumiàn.|Ở phía trước trường, bưu điện ở phía sau trường.
超市在左边，公园在右边。酒店在车站对面。|Chāoshì zài zuǒbian, gōngyuán zài yòubian. Jiǔdiàn zài chēzhàn duìmiàn.|Siêu thị ở bên trái, công viên bên phải. Khách sạn đối diện trạm xe.
洗手间在里面，车在外面。书在两本书中间，笔在旁边。|Xǐshǒujiān zài lǐmiàn, chē zài wàimiàn. Shū zài liǎng běn shū zhōngjiān, bǐ zài pángbiān.|Nhà vệ sinh ở trong, xe ở ngoài. Cuốn sách ở giữa hai cuốn khác, bút ở cạnh.
Miêu tả bản đồ bằng 5 câu có mốc rõ. Đổi vai hỏi 哪里 và tự kiểm tra trái/phải theo cùng hướng nhìn.
---
Hỏi đường ngắn
怎么走|zěnme zǒu|đi thế nào;一直|yīzhí|thẳng, liên tục;往|wǎng|về phía;左|zuǒ|trái;右|yòu|phải;拐|guǎi|rẽ;路口|lùkǒu|ngã đường;路|lù|đường;米|mǐ|mét;到|dào|đến
Chỉ đường theo từng bước: đi thẳng → đến mốc → rẽ. 往 + hướng + động từ như 往左拐. 一直走 trong tình huống này là đi thẳng; 米 là mét, khác 米饭. Hỏi lại mốc nếu chưa hiểu, không cần câu dài nhiều hướng. 到 có thể biểu thị đến nơi; chú ý giữ trình tự thực tế của đường đi.
请问，到银行怎么走？|Qǐngwèn, dào yínháng zěnme zǒu?|Xin hỏi, đến ngân hàng đi thế nào?
一直走，到路口往左拐。|Yīzhí zǒu, dào lùkǒu wǎng zuǒ guǎi.|Đi thẳng, đến ngã đường thì rẽ trái.
这条路走一百米，再往右拐吗？|Zhè tiáo lù zǒu yī bǎi mǐ, zài wǎng yòu guǎi ma?|Đi đường này một trăm mét rồi rẽ phải à?
对，银行在右边。|Duì, yínháng zài yòubian.|Đúng, ngân hàng ở bên phải.
Chỉ một đường có hai lần rẽ, người nghe nhắc lại. Chú giải: 条 tiáo là lượng từ cho đường; không cần suy rộng sang mọi danh từ dài.
---
Phương tiện
出租车|chūzūchē|taxi;火车|huǒchē|tàu hỏa;飞机|fēijī|máy bay;高铁|gāotiě|tàu cao tốc;骑|qí|đi xe đạp, cưỡi;开车|kāi chē|lái xe;票|piào|vé;张|zhāng|lượng từ cho vé, tờ;快|kuài|nhanh;慢|màn|chậm;方便|fāngbiàn|thuận tiện
坐 dùng khi là hành khách trên xe/tàu/máy bay; 骑自行车 là đi xe đạp; 开车 là lái xe. 张 dùng cho tấm vé. 快 và 慢 nói tốc độ; không nhầm kuài 快 với 块 đơn vị tiền. Chọn phương tiện theo xa/gần, thuận tiện và thời gian, chưa cần so sánh phức tạp bằng 比.
你坐出租车、火车还是飞机去？|Nǐ zuò chūzūchē, huǒchē háishi fēijī qù?|Bạn đi bằng taxi, tàu hỏa hay máy bay?
我坐高铁，买两张票。高铁很快。|Wǒ zuò gāotiě, mǎi liǎng zhāng piào. Gāotiě hěn kuài.|Tôi đi tàu cao tốc, mua hai vé. Tàu cao tốc nhanh.
我骑自行车，很慢，但是很方便。|Wǒ qí zìxíngchē, hěn màn, dànshì hěn fāngbiàn.|Tôi đi xe đạp, chậm nhưng tiện.
我开车去车站。|Wǒ kāi chē qù chēzhàn.|Tôi lái xe đến nhà ga.
Nêu hai lựa chọn đi lại và lý do bằng hai câu ngắn. Đối chiếu 坐/骑/开 với đúng phương tiện.
---
Đi đến một nơi
怎么去|zěnme qù|đi bằng cách nào;从|cóng|từ;离|lí|cách (khoảng cách);公里|gōnglǐ|kilômét;小时|xiǎoshí|giờ (khoảng thời gian);换车|huàn chē|đổi xe;下车|xià chē|xuống xe;上车|shàng chē|lên xe;站|zhàn|trạm, ga;出发|chūfā|xuất phát
从 A 到 B nêu hành trình; A 离 B… nêu khoảng cách. 小时 là thời lượng, khác 点 chỉ giờ đồng hồ. 上车/下车 là lên/xuống phương tiện, không phải 上班/下班. Hỏi 怎么去 thường cần phương tiện; 怎么走 thường hướng đường đi, tùy ngữ cảnh. Chia hành trình thành hai câu nếu có đổi xe.
从这里到机场怎么去？|Cóng zhèlǐ dào jīchǎng zěnme qù?|Từ đây đến sân bay đi thế nào?
这里离机场二十公里。坐地铁，一个小时到。|Zhèlǐ lí jīchǎng èrshí gōnglǐ. Zuò dìtiě, yī gè xiǎoshí dào.|Từ đây cách sân bay hai mươi kilômét. Đi tàu điện ngầm, một giờ đến.
在哪站换车？几点出发？|Zài nǎ zhàn huàn chē? Jǐ diǎn chūfā?|Đổi xe ở ga nào? Mấy giờ xuất phát?
九点出发，在学校站下车，再上车。|Jiǔ diǎn chūfā, zài xuéxiào zhàn xià chē, zài shàng chē.|Chín giờ xuất phát, xuống ở ga Trường Học rồi lên xe khác.
Lập hành trình hai chặng: từ đâu, đến đâu, phương tiện, thời lượng và chỗ đổi xe. “学校站” là tên ga giả định trong tình huống.
---
Khả năng và sự cho phép
会|huì|biết, có kỹ năng;能|néng|có khả năng, điều kiện;可以|kěyǐ|có thể, được phép;游泳|yóuyǒng|bơi;开|kāi|mở, lái;进|jìn|vào;用|yòng|dùng;拍照|pāi zhào|chụp ảnh;这里|zhèlǐ|ở đây;不能|bù néng|không thể
会 thường chỉ kỹ năng học được; 能 nhấn khả năng/điều kiện; 可以 hay dùng xin phép. Các nghĩa có vùng giao nhau, nên học qua tình huống thay vì quy tắc tuyệt đối. 我会开车 là biết lái; 今天不能开车 là hôm nay không có điều kiện lái. 不可以拍照 là không được phép chụp, không phải không biết cách chụp.
你会游泳、会开车吗？|Nǐ huì yóuyǒng, huì kāi chē ma?|Bạn biết bơi, biết lái xe không?
会，但是今天不能开车。|Huì, dànshì jīntiān bù néng kāi chē.|Biết, nhưng hôm nay không thể lái xe.
我能进吗？可以用手机拍照吗？|Wǒ néng jìn ma? Kěyǐ yòng shǒujī pāi zhào ma?|Tôi vào được không? Có được dùng điện thoại chụp ảnh không?
可以进，这里不可以拍照。|Kěyǐ jìn, zhèlǐ bù kěyǐ pāi zhào.|Có thể vào, ở đây không được chụp ảnh.
Viết ba tình huống: biết làm, hôm nay có điều kiện làm, xin phép làm. Chọn 会/能/可以 và tự giải thích lựa chọn.
---
Hẹn gặp
约|yuē|hẹn;见|jiàn|gặp;门口|ménkǒu|cổng, cửa ra vào;准时|zhǔnshí|đúng giờ;迟到|chídào|đến muộn;带|dài|mang theo;东西|dōngxi|đồ, vật;地址|dìzhǐ|địa chỉ;电话|diànhuà|điện thoại, số điện thoại;联系|liánxì|liên hệ
Lời hẹn rõ gồm ai, ngày giờ, nơi gặp và cách liên lạc. 门口 là mốc dễ nhận biết hơn chỉ tên một khu rộng. 准时 và 迟到 nói việc đúng/muộn giờ; 带 nhắc vật cần mang. 约 trong 我们约三点 là hẹn lúc ba giờ. Không cung cấp số điện thoại thật khi luyện nếu không muốn; dùng số giả định.
我们约明天下午三点见，好吗？|Wǒmen yuē míngtiān xiàwǔ sān diǎn jiàn, hǎo ma?|Mình hẹn gặp ba giờ chiều mai nhé?
好，在学校门口。我会准时，不迟到。|Hǎo, zài xuéxiào ménkǒu. Wǒ huì zhǔnshí, bù chídào.|Được, ở cổng trường. Tôi sẽ đúng giờ, không đến muộn.
请带东西和地址。你的电话是多少？|Qǐng dài dōngxi hé dìzhǐ. Nǐ de diànhuà shì duōshao?|Xin mang đồ và địa chỉ. Số điện thoại của bạn là bao nhiêu?
用手机联系吧。|Yòng shǒujī liánxì ba.|Liên hệ bằng điện thoại nhé.
Tạo lời hẹn 4 thông tin và nhắc lại toàn bộ để xác nhận. 会 trong lượt đáp còn có nghĩa dự đoán/sẽ, khác 会 kỹ năng ở bài trước.
---
Đổi giờ và xác nhận
改|gǎi|sửa, đổi;改天|gǎitiān|hôm khác;早|zǎo|sớm;晚|wǎn|muộn;行|xíng|được, ổn;没问题|méi wèntí|không vấn đề;确定|quèdìng|xác định, chắc chắn;收到|shōudào|đã nhận;消息|xiāoxi|tin nhắn, tin tức;再说|zài shuō|nói sau
Khi đổi hẹn, nêu thông tin cũ rồi đề nghị mới và xin xác nhận. 早/晚 có thể so với giờ đã biết; 早点儿 là sớm hơn chút. 行 trong câu trả lời đọc xíng, không phải háng trong 银行. 收到 xác nhận đã nhận tin, chưa tự động đồng nghĩa đồng ý mọi nội dung; nói thêm 行 hoặc 没问题 nếu chấp nhận.
三点太晚了，可以改早一点儿吗？|Sān diǎn tài wǎn le, kěyǐ gǎi zǎo yīdiǎnr ma?|Ba giờ muộn quá, đổi sớm hơn một chút được không?
行，两点没问题。|Xíng, liǎng diǎn méi wèntí.|Được, hai giờ không vấn đề.
确定是明天吗？还是改天再说？|Quèdìng shì míngtiān ma? Háishi gǎitiān zài shuō?|Chắc là ngày mai chứ? Hay hôm khác bàn tiếp?
确定。消息收到，明天两点见。|Quèdìng. Xiāoxi shōudào, míngtiān liǎng diǎn jiàn.|Chắc rồi. Đã nhận tin, hai giờ ngày mai gặp.
Viết tin đổi giờ, đối tác xác nhận cả ngày lẫn giờ. Tự kiểm tra 收到 có được kèm lời chấp nhận rõ không.
---
Ôn mua sắm và đi lại
路线|lùxiàn|lộ trình đường đi;地图|dìtú|bản đồ;找|zhǎo|tìm;地方|dìfang|nơi, chỗ;方便|fāngbiàn|thuận tiện;确定|quèdìng|xác định, chắc chắn;换|huàn|đổi;带|dài|mang theo
Tình huống tích hợp: hẹn bạn ở cửa hàng, chọn cách đi rồi đổi một món. Dùng bản đồ để nói tuyến đường, hỏi lại mốc và xác nhận giờ; không cần thêm cấu trúc phức. 找 là tìm, khác 找钱 là trả tiền thừa trong giao dịch. Hãy dành một lượt cho mỗi việc để tránh hội thoại chỉ có một người nói.
我在地图上找商店。这个地方怎么去？|Wǒ zài dìtú shang zhǎo shāngdiàn. Zhège dìfang zěnme qù?|Tôi tìm cửa hàng trên bản đồ. Đến chỗ này thế nào?
路线很方便，坐地铁，在学校站下车。|Lùxiàn hěn fāngbiàn, zuò dìtiě, zài xuéxiào zhàn xià chē.|Tuyến đi tiện, đi tàu điện ngầm, xuống ở ga Trường Học.
确定三点见吗？我带衣服去换。|Quèdìng sān diǎn jiàn ma? Wǒ dài yīfu qù huàn.|Chắc gặp lúc ba giờ chứ? Tôi mang áo đi đổi.
确定。先换衣服，再买茶吧。|Quèdìng. Xiān huàn yīfu, zài mǎi chá ba.|Chắc rồi. Đổi áo trước rồi mua trà nhé.
Thêm 2–4 lượt cho hội thoại thành 6–8 lượt, có hỏi đường, đổi đồ và xác nhận giá. Đọc lại xem thời gian và tuyến đường có khớp không.
---
Sở thích
爱好|àihào|sở thích;看书|kàn shū|đọc sách;听|tīng|nghe;音乐|yīnyuè|âm nhạc;电影|diànyǐng|phim;看|kàn|xem, nhìn;唱歌|chàng gē|hát;跳舞|tiào wǔ|nhảy múa;运动|yùndòng|vận động, thể thao;跑步|pǎo bù|chạy bộ;打球|dǎ qiú|chơi bóng
Nói sở thích bằng 喜欢 + hoạt động; 爱好 là danh từ trong 你的爱好是什么. 看 dùng đọc/xem theo tân ngữ; 听 đi với âm thanh. 唱歌/跳舞/跑步 là cụm hoạt động, không cần thêm 做. Đừng chỉ liệt kê: nói một sở thích, thời điểm và người cùng làm để thành thông tin có ích.
你的爱好是什么？|Nǐ de àihào shì shénme?|Sở thích của bạn là gì?
我喜欢看书、听音乐，也喜欢看电影。|Wǒ xǐhuan kàn shū, tīng yīnyuè, yě xǐhuan kàn diànyǐng.|Tôi thích đọc sách, nghe nhạc, cũng thích xem phim.
我喜欢唱歌和跳舞。你喜欢运动吗？|Wǒ xǐhuan chàng gē hé tiào wǔ. Nǐ xǐhuan yùndòng ma?|Tôi thích hát và nhảy. Bạn thích thể thao không?
喜欢，我跑步，也打球。|Xǐhuan, wǒ pǎo bù, yě dǎ qiú.|Có, tôi chạy bộ và chơi bóng.
Nói ba sở thích, một hoạt động không thích và một thời điểm thường làm. Đối chiếu 看电影 với 听音乐.
---
Thời gian rảnh
周末|zhōumò|cuối tuần;空闲|kòngxián|rảnh rỗi;常常|chángcháng|thường xuyên;有时候|yǒu shíhou|đôi khi;总是|zǒngshì|luôn luôn;每周|měi zhōu|mỗi tuần;次|cì|lần;小时|xiǎoshí|giờ (khoảng thời gian);放松|fàngsōng|thư giãn;散步|sàn bù|đi dạo
Trạng từ tần suất thường trước động từ: 我常常看书. 每周三次 nói ba lần mỗi tuần; 三个小时 nói ba giờ thời lượng. 总是 mạnh hơn 常常 và 有时候; đừng dùng nếu chỉ làm đôi khi. 空闲 là rảnh, 有空 đã học là có thời gian rảnh. Tạo lịch phù hợp thực tế để người nghe hỏi tiếp.
你周末有空闲时间吗？|Nǐ zhōumò yǒu kòngxián shíjiān ma?|Cuối tuần bạn có thời gian rảnh không?
有。我常常散步，有时候看电影。|Yǒu. Wǒ chángcháng sàn bù, yǒu shíhou kàn diànyǐng.|Có. Tôi thường đi dạo, đôi khi xem phim.
你每周运动几次？|Nǐ měi zhōu yùndòng jǐ cì?|Mỗi tuần bạn tập thể thao mấy lần?
三次，每次一个小时。我总是听音乐放松。|Sān cì, měi cì yī gè xiǎoshí. Wǒ zǒngshì tīng yīnyuè fàngsōng.|Ba lần, mỗi lần một giờ. Tôi luôn nghe nhạc để thư giãn.
Kể lịch rảnh dùng ba mức tần suất. Viết một câu có số lần và một câu có thời lượng, không trộn 次 với 小时.
---
Rủ người khác tham gia
一起|yīqǐ|cùng nhau;参加|cānjiā|tham gia;活动|huódòng|hoạt động;愿意|yuànyì|sẵn lòng;好主意|hǎo zhǔyi|ý hay;有意思|yǒu yìsi|thú vị;当然|dāngrán|tất nhiên;下次|xià cì|lần sau;可惜|kěxī|tiếc;为什么|wèishénme|tại sao
Lời mời có hoạt động và thời gian: 周末一起…吧. 愿意 hỏi sự sẵn lòng; 会 không thay được nghĩa này. Từ chối lịch sự có cảm ơn hoặc tiếc, lý do ngắn và gợi ý lần sau. 为什么 hỏi lý do, phần vì…nên… sẽ học tuần sau. Không coi việc từ chối là câu trả lời sai trong bài tự luyện.
周末一起参加活动吧！你愿意吗？|Zhōumò yīqǐ cānjiā huódòng ba! Nǐ yuànyì ma?|Cuối tuần cùng tham gia hoạt động nhé! Bạn sẵn lòng không?
当然，好主意！活动有意思吗？|Dāngrán, hǎo zhǔyi! Huódòng yǒu yìsi ma?|Tất nhiên, ý hay! Hoạt động có thú vị không?
有意思。可惜我妹妹不能去。|Yǒu yìsi. Kěxī wǒ mèimei bù néng qù.|Thú vị. Tiếc là em gái tôi không đi được.
为什么？她下次可以参加吗？|Wèishénme? Tā xià cì kěyǐ cānjiā ma?|Tại sao? Lần sau em ấy có thể tham gia không?
Đóng hai tình huống nhận và từ chối lời mời. Mỗi tình huống có hoạt động, thời gian và câu đáp lịch sự.
---
Thời tiết
天气|tiānqì|thời tiết;晴天|qíngtiān|trời nắng;阴天|yīntiān|trời âm u;下雨|xià yǔ|mưa;下雪|xià xuě|tuyết rơi;风|fēng|gió;冷|lěng|lạnh;热|rè|nóng;度|dù|độ (nhiệt độ);春天|chūntiān|mùa xuân;夏天|xiàtiān|mùa hè
Hỏi 天气怎么样 để biết thời tiết. Nói 今天下雨 hoặc 今天很冷; không đặt 是 trước 冷/热 trong câu miêu tả cơ bản. 度 là đơn vị độ trong bối cảnh nhiệt độ. Các mùa không có thời tiết giống nhau ở mọi nơi; hội thoại là tình huống giả định, không phải dự báo. Học thời tiết để quyết định hoạt động.
今天天气怎么样？|Jīntiān tiānqì zěnmeyàng?|Thời tiết hôm nay thế nào?
今天是阴天，有风，十度，很冷。|Jīntiān shì yīntiān, yǒu fēng, shí dù, hěn lěng.|Hôm nay âm u, có gió, mười độ, lạnh.
这里春天下雨，夏天很热。明天是晴天吗？|Zhèlǐ chūntiān xià yǔ, xiàtiān hěn rè. Míngtiān shì qíngtiān ma?|Ở đây mùa xuân có mưa, mùa hè nóng. Mai trời nắng à?
不是，明天下雪。|Bù shì, míngtiān xià xuě.|Không, mai có tuyết.
Nói thời tiết ở nơi bạn ở và nêu một hoạt động phù hợp. Chú giải: 怎么样 zěnmeyàng = thế nào; đây là từ hỏi mới sẽ ôn ở bài kế.
---
Cảm giác nóng và lạnh
怎么样|zěnmeyàng|thế nào;有点儿|yǒudiǎnr|hơi (thường điều không mong muốn);非常|fēicháng|rất, vô cùng;舒服|shūfu|dễ chịu;凉快|liángkuai|mát mẻ;暖和|nuǎnhuo|ấm áp;秋天|qiūtiān|mùa thu;冬天|dōngtiān|mùa đông;穿|chuān|mặc, mang;外套|wàitào|áo khoác
有点儿 đứng trước tính từ: 有点儿冷, thường nêu điều không như ý. 一点儿 đứng sau tính từ trong yêu cầu: 便宜一点儿; không hoán đổi hai mẫu tùy ý. 很 thường là liên kết miêu tả trung tính; 非常 nhấn mạnh hơn. 凉快 dễ chịu vì mát, 冷 là lạnh; lựa chọn từ theo cảm nhận, không chỉ nhiệt kế.
秋天天气怎么样？|Qiūtiān tiānqì zěnmeyàng?|Mùa thu thời tiết thế nào?
很凉快，非常舒服。春天很暖和。|Hěn liángkuai, fēicháng shūfu. Chūntiān hěn nuǎnhuo.|Mát mẻ, rất dễ chịu. Mùa xuân ấm áp.
冬天有点儿冷。你穿什么？|Dōngtiān yǒudiǎnr lěng. Nǐ chuān shénme?|Mùa đông hơi lạnh. Bạn mặc gì?
我穿外套。|Wǒ chuān wàitào.|Tôi mặc áo khoác.
Viết hai câu miêu tả dễ chịu và hai câu có 有点儿. Tự sửa nếu đặt 一点儿 trước 冷 trong mẫu vừa học.
---
Chọn hoạt động theo thời tiết
因为|yīnwèi|bởi vì;所以|suǒyǐ|cho nên;如果|rúguǒ|nếu;就|jiù|thì (kết quả);雨伞|yǔsǎn|ô, dù;忘|wàng|quên;觉得|juéde|cảm thấy, thấy rằng;出去|chūqù|đi ra ngoài;留|liú|ở lại;决定|juédìng|quyết định
因为 nêu nguyên nhân, 所以 nêu kết quả; tiếng Trung có thể dùng cả hai trong một cặp. 如果…就… là nếu…thì…; ở đây chỉ luyện điều kiện đơn giản về thời tiết. 觉得 giới thiệu nhận xét cá nhân, không phải sự thật tuyệt đối. Chia nguyên nhân và quyết định thành hai vế ngắn, giữ cùng chủ đề.
因为下雨，所以我不想出去。|Yīnwèi xià yǔ, suǒyǐ wǒ bù xiǎng chūqù.|Vì mưa nên tôi không muốn ra ngoài.
如果去公园，就带雨伞。不要忘。|Rúguǒ qù gōngyuán, jiù dài yǔsǎn. Bù yào wàng.|Nếu đi công viên thì mang ô. Đừng quên.
我觉得有点儿冷，决定留在家里。|Wǒ juéde yǒudiǎnr lěng, juédìng liú zài jiā lǐ.|Tôi thấy hơi lạnh, quyết định ở lại nhà.
好，我们一起看电影吧。|Hǎo, wǒmen yīqǐ kàn diànyǐng ba.|Được, mình cùng xem phim nhé.
Nêu một lựa chọn và lý do bằng 因为…所以…. Thêm một phương án dự phòng bằng 如果…就…. Chú giải: 家里 jiā lǐ = trong nhà; 不要 + động từ là lời nhắc đừng làm.
---
Cơ thể và cảm giác
身体|shēntǐ|cơ thể, sức khỏe;头|tóu|đầu;眼睛|yǎnjing|mắt;耳朵|ěrduo|tai;手|shǒu|tay;脚|jiǎo|chân, bàn chân;肚子|dùzi|bụng;疼|téng|đau;累|lèi|mệt;感觉|gǎnjué|cảm giác, cảm thấy
Nói chỗ đau bằng bộ phận + 疼: 我头疼. 身体 nói cơ thể hoặc sức khỏe tùy câu. 感觉 giới thiệu cảm nhận; ở đây chỉ mô tả ngôn ngữ, không suy ra chẩn đoán. Hãy nói vị trí và cảm giác rõ, không tự dùng từ bệnh chưa học. Có thể dùng ảnh phác cơ thể do mình vẽ để chỉ khi luyện.
你身体怎么样？|Nǐ shēntǐ zěnmeyàng?|Sức khỏe bạn thế nào?
我感觉很累，头疼，眼睛也疼。|Wǒ gǎnjué hěn lèi, tóu téng, yǎnjing yě téng.|Tôi cảm thấy mệt, đau đầu, mắt cũng đau.
耳朵、手、脚和肚子疼吗？|Ěrduo, shǒu, jiǎo hé dùzi téng ma?|Tai, tay, chân và bụng có đau không?
肚子不疼，脚有点儿疼。|Dùzi bù téng, jiǎo yǒudiǎnr téng.|Bụng không đau, chân hơi đau.
Chỉ ba bộ phận và nói câu mô tả cảm giác giả định. Tự kiểm tra đây là luyện diễn đạt, không phải đánh giá tình trạng sức khỏe.
---
Báo tình trạng không khỏe
不舒服|bù shūfu|không khỏe, khó chịu;生病|shēng bìng|bị bệnh;感冒|gǎnmào|cảm;发烧|fā shāo|sốt;咳嗽|késou|ho;嗓子|sǎngzi|cổ họng;牙|yá|răng;看病|kàn bìng|đi khám;药|yào|thuốc;病人|bìngrén|người bệnh
Báo không khỏe bằng 我不舒服, rồi nói triệu chứng đã biết. 生病 nói bị bệnh nói chung; 感冒 là từ chỉ cảm, không phải kết luận chỉ dựa vào ho hay sốt. 看病 là đi khám, khác 看书. Từ 药 chỉ để nhận diện và hỏi, bài không hướng dẫn dùng thuốc. Khi luyện hãy dùng tình huống giả định, không tự chẩn đoán qua từ vựng.
你不舒服吗？|Nǐ bù shūfu ma?|Bạn không khỏe à?
我生病了，有点儿发烧，也咳嗽。|Wǒ shēng bìng le, yǒudiǎnr fā shāo, yě késou.|Tôi bị bệnh, hơi sốt và ho.
嗓子疼还是牙疼？你去看病吗？|Sǎngzi téng háishi yá téng? Nǐ qù kàn bìng ma?|Đau họng hay đau răng? Bạn đi khám không?
嗓子疼。我是病人，我想问医生：是感冒吗？需要药吗？|Sǎngzi téng. Wǒ shì bìngrén, wǒ xiǎng wèn yīshēng: shì gǎnmào ma? Xūyào yào ma?|Đau họng. Tôi là người bệnh, tôi muốn hỏi bác sĩ: Có phải cảm không? Có cần thuốc không?
Diễn tập báo tình trạng và hỏi người có chuyên môn, không tự trả lời tên bệnh hoặc thuốc. Chú giải: 问 wèn = hỏi; 了 ở 生病了 báo tình trạng mới, sẽ học kỹ tuần 18.
---
Đề nghị nghỉ và nhờ giúp
请假|qǐng jià|xin nghỉ;帮忙|bāng máng|giúp một việc;给|gěi|đưa, cho;拿|ná|cầm, lấy;送|sòng|đưa, tiễn;等一下|děng yīxià|đợi một chút;注意|zhùyì|chú ý;小心|xiǎoxīn|cẩn thận;休息|xiūxi|nghỉ ngơi;谢谢|xièxie|cảm ơn
Nhờ giúp bằng 请 + hành động hoặc 你可以帮忙吗. 给 + người + vật diễn tả đưa cho; 送 + người + địa điểm có thể là đưa người tới đó. 请假 là xin phép nghỉ, khác 休息 là nghỉ ngơi. 注意 và 小心 là nhắc chú ý/cẩn thận trong giao tiếp. Đây là lời thoại xin hỗ trợ, không phải hướng dẫn điều trị.
老师，我不舒服，想请假休息。|Lǎoshī, wǒ bù shūfu, xiǎng qǐng jià xiūxi.|Thưa thầy/cô, em không khỏe, muốn xin nghỉ.
可以。你需要帮忙吗？|Kěyǐ. Nǐ xūyào bāng máng ma?|Được. Em cần giúp không?
请给我拿包，送我回家。谢谢！|Qǐng gěi wǒ ná bāo, sòng wǒ huí jiā. Xièxie!|Xin lấy giúp tôi chiếc túi và đưa tôi về nhà. Cảm ơn!
等一下，注意车，小心！|Děng yīxià, zhùyì chē, xiǎoxīn!|Đợi chút, chú ý xe, cẩn thận!
Viết lời xin nghỉ với lý do ngắn và hai lời nhờ cụ thể. Đối chiếu 请假 với 休息, không thay một từ cho cả hai nghĩa.
---
Việc hôm qua
昨天|zuótiān|hôm qua;了|le|trợ từ hoàn thành, thay đổi;已经|yǐjīng|đã;还没|hái méi|vẫn chưa;买了|mǎi le|đã mua (mẫu);做了|zuò le|đã làm (mẫu);事情|shìqing|việc, sự việc;打电话|dǎ diànhuà|gọi điện;回来|huílái|trở về (phía người nói);晚上|wǎnshang|buổi tối
了 sau động từ trong 买了… đánh dấu sự hoàn tất theo tình huống, không phải “thì quá khứ” cho mọi câu. Mốc 昨天 cho biết hôm qua; câu trạng thái quá khứ không luôn cần 了. Phủ định việc chưa làm dùng 没/还没 + động từ, thường không giữ 了 hoàn thành. 买了/做了 ở từ vựng là mẫu nhận diện, không phải một động từ mới độc lập. 了 cuối câu còn có thể báo thay đổi như bài trước.
昨天你做了什么事情？|Zuótiān nǐ zuò le shénme shìqing?|Hôm qua bạn đã làm việc gì?
我买了书，也给妈妈打电话了。|Wǒ mǎi le shū, yě gěi māma dǎ diànhuà le.|Tôi mua sách, cũng đã gọi điện cho mẹ.
你已经回来了吗？|Nǐ yǐjīng huílái le ma?|Bạn đã về rồi à?
还没。我昨天晚上在公司工作。|Hái méi. Wǒ zuótiān wǎnshang zài gōngsī gōngzuò.|Vẫn chưa. Tối qua tôi làm việc ở công ty.
Kể ba việc hôm qua và một việc chưa làm. Khoanh mốc thời gian; giải thích vì sao không gắn 了 vào mọi câu chỉ vì có 昨天.
---
Trải nghiệm quen thuộc
过|guo|trợ từ trải nghiệm;以前|yǐqián|trước khi, trước đây;旅游|lǚyóu|du lịch;北京|Běijīng|Bắc Kinh;上海|Shànghǎi|Thượng Hải;地方|dìfang|nơi, chỗ;第一次|dì yī cì|lần đầu tiên;从来|cónglái|từ trước đến nay;没有|méiyǒu|không có;印象|yìnxiàng|ấn tượng
Động từ + 过 nói từng có trải nghiệm: 我去过北京. Phủ định 没去过, không dùng 不去过 cho nghĩa chưa từng. 了 trong 我去了北京 tập trung sự việc, còn 去过 nói kinh nghiệm; chúng không thay thế mọi chỗ. 从来没…过 nhấn chưa từng. 北京/上海 là địa danh, thêm ở đây để diễn tập du lịch, không yêu cầu kiến thức địa lý.
你以前去过北京旅游吗？|Nǐ yǐqián qù guo Běijīng lǚyóu ma?|Trước đây bạn từng đi du lịch Bắc Kinh chưa?
去过。第一次去的时候，印象很好。|Qù guo. Dì yī cì qù de shíhou, yìnxiàng hěn hǎo.|Từng đi. Lần đầu đến, tôi có ấn tượng tốt.
上海这个地方呢？|Shànghǎi zhège dìfang ne?|Còn nơi Thượng Hải thì sao?
我从来没有去过上海。|Wǒ cónglái méiyǒu qù guo Shànghǎi.|Tôi chưa từng đến Thượng Hải.
Hỏi đáp ba trải nghiệm ăn/đi/xem có thật hoặc giả định, gồm một câu phủ định. 对 chiếu 去过 với 去了 bằng tiếng Việt.
---
Kể và so sánh
比|bǐ|hơn (so sánh);更|gèng|hơn nữa;高|gāo|cao;矮|ǎi|thấp (người);年轻|niánqīng|trẻ;以前|yǐqián|trước khi, trước đây;一样|yīyàng|giống nhau;不同|bùtóng|khác nhau;城市|chéngshì|thành phố;安静|ānjìng|yên tĩnh
A 比 B + tính từ nói A hơn B: 哥哥比我高. Không thêm 很 ngay trước tính từ trong mẫu so sánh cơ bản này. A 和 B 一样… nói ngang bằng; 更 nhấn hơn so với mốc đã có. Dùng đối tượng và tiêu chí rõ; không so sánh mơ hồ. Đoạn đọc đi kèm nối trải nghiệm, sinh hoạt và so sánh, có dịch để tự kiểm tra sau khi thử đọc.
哥哥比我高，我比他矮，但是我比他年轻。|Gēge bǐ wǒ gāo, wǒ bǐ tā ǎi, dànshì wǒ bǐ tā niánqīng.|Anh cao hơn tôi, tôi thấp hơn anh nhưng trẻ hơn anh.
这个城市和以前不同吗？|Zhège chéngshì hé yǐqián bùtóng ma?|Thành phố này khác trước không?
不同，现在更安静。|Bùtóng, xiànzài gèng ānjìng.|Khác, bây giờ yên tĩnh hơn.
我和妹妹一样喜欢这里。|Wǒ hé mèimei yīyàng xǐhuan zhèlǐ.|Tôi và em gái đều thích nơi này như nhau.
Nói 2–3 phút kể trải nghiệm và hai so sánh; đọc đoạn bổ sung rồi tìm mốc thời gian và tiêu chí so sánh.
---
Kể một ngày bằng đoạn văn
首先|shǒuxiān|trước hết;最后|zuìhòu|cuối cùng;接着|jiēzhe|tiếp đó;一边|yībiān|vừa (trong vừa…vừa…);一边…一边…|yībiān…yībiān…|vừa…vừa…;日记|rìjì|nhật ký;段落|duànluò|đoạn văn;清楚|qīngchu|rõ ràng;顺序|shùnxù|thứ tự;写|xiě|viết
Đoạn văn cần một chủ đề và thứ tự rõ. 首先/接着/最后 tạo khung mở/tiếp/kết. 一边…一边… mô tả hai hoạt động đồng thời, khác 先…再… theo thứ tự; chỉ ghép các việc thực tế có thể làm cùng nhau. 日记 thường kể từ góc nhìn 我. Viết câu ngắn trước rồi thêm liên từ, không nối tất cả bằng 和.
你写日记吗？段落的顺序清楚吗？|Nǐ xiě rìjì ma? Duànluò de shùnxù qīngchu ma?|Bạn viết nhật ký không? Thứ tự đoạn văn rõ không?
首先，我六点起床，接着吃早饭。|Shǒuxiān, wǒ liù diǎn qǐchuáng, jiēzhe chī zǎofàn.|Trước hết tôi dậy lúc sáu giờ, tiếp đó ăn sáng.
晚上我一边听音乐一边做饭。|Wǎnshang wǒ yībiān tīng yīnyuè yībiān zuò fàn.|Tối tôi vừa nghe nhạc vừa nấu cơm.
最后，我写三句话，然后睡觉。|Zuìhòu, wǒ xiě sān jù huà, ránhòu shuìjiào.|Cuối cùng tôi viết ba câu rồi ngủ.
Viết 8–10 câu một ngày, gồm mở/tiếp/kết và một cặp đồng thời hợp lý. Chú giải: 句话 jù huà = câu nói, 句 jù là lượng từ cho câu.
---
Hỏi tiếp để duy trì hội thoại
然后呢|ránhòu ne|rồi sao nữa;真的|zhēnde|thật;为什么|wèishénme|tại sao;怎么办|zěnme bàn|làm thế nào đây;可能|kěnéng|có thể, có lẽ;觉得|juéde|cảm thấy, thấy rằng;听说|tīngshuō|nghe nói;告诉|gàosu|nói cho biết;明白|míngbai|hiểu;再|zài|lại, thêm lần nữa
Giữ hội thoại bằng câu hỏi bám câu vừa nghe: 然后呢 hỏi diễn biến; 为什么 hỏi lý do; 怎么办 hỏi cách xử lý. 听说 giới thiệu điều nghe được, 可能 thể hiện chưa chắc. Khi không hiểu, xin nói lại thay vì giả vờ đã hiểu. 再说一次 là nói thêm lần nữa, khác 又 sẽ học ở tin nhắn. Cùng chữ 再 được tái dùng với nghĩa liên quan, không thêm ID mới để tăng số từ.
听说你去过上海，真的吗？|Tīngshuō nǐ qù guo Shànghǎi, zhēnde ma?|Nghe nói bạn từng đến Thượng Hải, thật không?
真的。我觉得那里很好。|Zhēnde. Wǒ juéde nàlǐ hěn hǎo.|Thật. Tôi thấy nơi đó rất tốt.
然后呢？可以告诉我为什么吗？|Ránhòu ne? Kěyǐ gàosu wǒ wèishénme ma?|Rồi sao nữa? Có thể nói cho tôi vì sao không?
我可能说得不清楚。你不明白怎么办？请我再说一次吧。|Wǒ kěnéng shuō de bù qīngchu. Nǐ bù míngbai zěnme bàn? Qǐng wǒ zài shuō yī cì ba.|Có lẽ tôi nói chưa rõ. Bạn không hiểu thì làm sao? Hãy nhờ tôi nói lại một lần nhé.
Hội thoại 6 lượt có hai câu hỏi tiếp và một lần xin nhắc lại. Chú giải: 得 de nối động từ với phần đánh giá cách làm trong 说得不清楚.
---
Đọc thông báo ngắn
通知|tōngzhī|thông báo;开放|kāifàng|mở cửa (cho công chúng);关门|guān mén|đóng cửa;入口|rùkǒu|lối vào;出口|chūkǒu|lối ra;免费|miǎnfèi|miễn phí;请勿|qǐng wù|xin đừng (biển báo);禁止|jìnzhǐ|cấm;吸烟|xī yān|hút thuốc;安静|ānjìng|yên tĩnh
Đọc thông báo theo mục tiêu: ai/nơi nào, thời gian, hành động cần làm. 请勿 và 禁止 thường trên biển báo, sắc thái khác lời mời 请. 免费 là không mất phí trong phạm vi thông báo, không suy ra mọi dịch vụ đều miễn phí. Gạch dưới số giờ và cổng trước, sau đó đọc chi tiết; không cần dịch từng chữ mới tìm được thông tin.
通知：图书馆上午九点开放，下午五点关门。|Tōngzhī: túshūguǎn shàngwǔ jiǔ diǎn kāifàng, xiàwǔ wǔ diǎn guān mén.|Thông báo: thư viện mở 9 giờ sáng, đóng 5 giờ chiều.
入口在左边，出口在右边。|Rùkǒu zài zuǒbian, chūkǒu zài yòubian.|Lối vào bên trái, lối ra bên phải.
看书免费。请勿在这里打电话。|Kàn shū miǎnfèi. Qǐng wù zài zhèlǐ dǎ diànhuà.|Đọc sách miễn phí. Xin đừng gọi điện ở đây.
禁止吸烟。请安静。|Jìnzhǐ xī yān. Qǐng ānjìng.|Cấm hút thuốc. Xin giữ yên lặng.
Ẩn nghĩa, tìm giờ mở/đóng, lối vào và hai điều không được làm. Viết thông báo 4 câu cho lớp học giả định.
---
Kế hoạch cuối tuần
打算|dǎsuàn|dự định;计划|jìhuà|kế hoạch;准备|zhǔnbèi|chuẩn bị;爬山|pá shān|leo núi;旅行|lǚxíng|du lịch, chuyến đi;参观|cānguān|tham quan;博物馆|bówùguǎn|bảo tàng;有名|yǒumíng|nổi tiếng;票|piào|vé;提前|tíqián|trước, sớm hơn
打算 + động từ nêu dự định; 计划 có thể là danh từ kế hoạch hoặc động từ lên kế hoạch. 准备 là chuẩn bị, không bảo đảm việc đã diễn ra. 参观 dùng thăm quan nơi trưng bày/cơ sở, khác 见面 gặp người. 提前买票 là mua vé trước. Trình bày kế hoạch theo ngày → nơi → hoạt động → chuẩn bị.
你周末有什么计划？打算去旅行吗？|Nǐ zhōumò yǒu shénme jìhuà? Dǎsuàn qù lǚxíng ma?|Cuối tuần bạn có kế hoạch gì? Định đi du lịch không?
我打算爬山，也想参观博物馆。|Wǒ dǎsuàn pá shān, yě xiǎng cānguān bówùguǎn.|Tôi định leo núi, cũng muốn thăm bảo tàng.
那个博物馆很有名。你准备好了吗？|Nàge bówùguǎn hěn yǒumíng. Nǐ zhǔnbèi hǎo le ma?|Bảo tàng đó nổi tiếng. Bạn chuẩn bị xong chưa?
还没。我想提前买票。|Hái méi. Wǒ xiǎng tíqián mǎi piào.|Chưa. Tôi muốn mua vé trước.
Nêu kế hoạch hai ngày và một việc cần chuẩn bị. Chú giải: 好 sau động từ trong 准备好 là xong/sẵn sàng, không chỉ nghĩa tốt.
---
Hẹn và thay đổi kế hoạch
取消|qǔxiāo|hủy;推迟|tuīchí|hoãn;提前|tíqián|trước, sớm hơn;安排|ānpái|sắp xếp;会议|huìyì|cuộc họp;突然|tūrán|đột nhiên;重要|zhòngyào|quan trọng;合适|héshì|vừa, phù hợp;抱歉|bàoqiàn|xin lỗi, lấy làm tiếc;原因|yuányīn|nguyên nhân
Phân biệt 取消 là hủy, 推迟 là dời muộn và 提前 là sớm hơn; ba việc có kết quả khác nhau. Khi thay kế hoạch, xin lỗi, nêu lý do đủ ngắn, đề nghị giờ mới và xác nhận. 原因 là danh từ, 因为 mở mệnh đề lý do. 安排 là sắp xếp việc/thời gian; không cần đưa quá nhiều chi tiết cá nhân.
抱歉，我突然有重要会议。|Bàoqiàn, wǒ tūrán yǒu zhòngyào huìyì.|Xin lỗi, tôi đột nhiên có cuộc họp quan trọng.
我们取消安排，还是推迟见面？|Wǒmen qǔxiāo ānpái, háishi tuīchí jiànmiàn?|Mình hủy lịch hay hoãn gặp?
推迟到四点合适吗？不能提前，原因是我上午要工作。|Tuīchí dào sì diǎn héshì ma? Bù néng tíqián, yuányīn shì wǒ shàngwǔ yào gōngzuò.|Hoãn đến bốn giờ có phù hợp không? Không thể sớm hơn, vì sáng tôi phải làm.
没问题，四点见。|Méi wèntí, sì diǎn jiàn.|Không vấn đề, bốn giờ gặp.
Soạn hai lời thay hẹn: một hoãn, một hủy; đối tác phải nhắc đúng kết quả mới. Tự kiểm tra không nhầm 推迟 với 提前.
---
Viết tin nhắn ngắn
短信|duǎnxìn|tin nhắn SMS;发|fā|gửi, phát;回复|huífù|trả lời;确认|quèrèn|xác nhận;收到|shōudào|đã nhận;马上|mǎshàng|ngay;稍等|shāo děng|đợi một lát;又|yòu|lại (việc lặp đã xảy ra);记得|jìde|nhớ;见面|jiànmiàn|gặp mặt
Tin nhắn ngắn vẫn cần người/việc, thời gian và phản hồi. 回复 là trả lời, 确认 là xác nhận một nội dung cụ thể. 再 thường hướng lần tới như 再说一次; 又 thường nói việc lặp đã xảy ra như 又迟到了. 记得带… nhắc nhớ mang. Không đánh giá bài viết bằng một câu mẫu duy nhất; dùng checklist rõ ràng.
我发短信确认：明天三点在门口见面。|Wǒ fā duǎnxìn quèrèn: míngtiān sān diǎn zài ménkǒu jiànmiàn.|Tôi gửi tin xác nhận: mai ba giờ gặp ở cổng.
收到，我马上回复。记得带票。|Shōudào, wǒ mǎshàng huífù. Jìde dài piào.|Đã nhận, tôi trả lời ngay. Nhớ mang vé.
请稍等，我又迟到了，抱歉！|Qǐng shāo děng, wǒ yòu chídào le, bàoqiàn!|Xin đợi một lát, tôi lại đến muộn rồi, xin lỗi!
没关系，到了请联系我。|Méi guānxi, dào le qǐng liánxì wǒ.|Không sao, đến nơi hãy liên hệ tôi.
Viết 3 tin: hẹn, thay đổi, xác nhận. Mỗi tin 2–3 câu và có đủ ngày/giờ/nơi khi cần; tự đối chiếu 又 và 再.
---
Đọc thực đơn
主食|zhǔshí|món chính từ ngũ cốc;饮料|yǐnliào|đồ uống;推荐|tuījiàn|giới thiệu, gợi ý;特色|tèsè|đặc trưng, đặc sản;牛肉|niúròu|thịt bò;鸡肉|jīròu|thịt gà;蔬菜|shūcài|rau;不辣|bù là|không cay;每|měi|mỗi;份|fèn|phần (lượng từ)
Đọc thực đơn bằng nhóm mục, tên món, đơn vị và giá. 每份 là mỗi phần; không nhầm giá mỗi phần với tổng hóa đơn. 特色 có thể là nét đặc trưng, trong 菜单 chỉ món đặc trưng của quán. Nêu yêu cầu 不辣 rõ ràng; bài không hướng dẫn lựa chọn ăn uống theo bệnh lý. Từ quen được tái dùng trong văn bản mới.
菜单：主食有牛肉面、鸡肉饭。|Càidān: zhǔshí yǒu niúròu miàn, jīròu fàn.|Thực đơn: món chính có mì bò, cơm gà.
蔬菜每份十元，饮料每杯五元。|Shūcài měi fèn shí yuán, yǐnliào měi bēi wǔ yuán.|Rau mỗi phần mười tệ, đồ uống mỗi ly năm tệ.
推荐什么特色菜？我要不辣的。|Tuījiàn shénme tèsè cài? Wǒ yào bù là de.|Gợi ý món đặc trưng nào? Tôi muốn loại không cay.
推荐牛肉面，每碗二十元。|Tuījiàn niúròu miàn, měi wǎn èrshí yuán.|Gợi ý mì bò, mỗi bát hai mươi tệ.
Ẩn nghĩa, tìm giá một bát mì và một phần rau, tính tổng rồi gọi món. Chú giải: 面 miàn trong 牛肉面 = mì; 饭 fàn trong 鸡肉饭 = cơm, dạng ghép ngắn của từ đã học.
---
Đọc bảng giá và biển chỉ dẫn
票价|piàojià|giá vé;成人|chéngrén|người lớn;儿童|értóng|trẻ em;半价|bànjià|nửa giá;营业|yíngyè|kinh doanh, mở cửa bán;时间表|shíjiānbiǎo|thời gian biểu;楼|lóu|tầng, tòa nhà;层|céng|tầng (lượng từ);电梯|diàntī|thang máy;楼梯|lóutī|cầu thang bộ
Tìm đúng nhóm người và đơn vị trước khi đọc số tiền. 成人票价 khác 儿童半价. 营业时间 nói giờ hoạt động của cơ sở kinh doanh; 时间表 là lịch. 二楼 và 第二层 đều chỉ tầng hai trong các cách dùng được dạy. Không suy ra chính sách ngoài văn bản: nếu bảng không nói độ tuổi trẻ em thì phải hỏi thêm.
票价：成人四十元，儿童半价。|Piàojià: chéngrén sìshí yuán, értóng bànjià.|Giá vé: người lớn bốn mươi tệ, trẻ em nửa giá.
营业时间表：上午九点到下午六点。|Yíngyè shíjiānbiǎo: shàngwǔ jiǔ diǎn dào xiàwǔ liù diǎn.|Lịch hoạt động: 9 giờ sáng đến 6 giờ chiều.
入口在一楼，出口在第二层。|Rùkǒu zài yī lóu, chūkǒu zài dì èr céng.|Lối vào ở tầng một, lối ra ở tầng hai.
请坐电梯，也可以走楼梯。|Qǐng zuò diàntī, yě kěyǐ zǒu lóutī.|Mời đi thang máy, cũng có thể đi cầu thang bộ.
Tìm giá vé trẻ em, giờ đóng cửa và tầng lối ra. Viết một câu hỏi về thông tin bảng chưa nêu; không tự điền chính sách tuổi.
---
Tra cứu thông tin trong đoạn ngắn
信息|xìnxī|thông tin;查|chá|tra, kiểm tra;找到|zhǎodào|tìm thấy;内容|nèiróng|nội dung;日期|rìqī|ngày tháng;地点|dìdiǎn|địa điểm;报名|bào míng|đăng ký;人数|rénshù|số người;名|míng|lượng từ cho người (trang trọng);要求|yāoqiú|yêu cầu
Đọc có mục đích: xác định câu hỏi cần trả lời rồi tìm ngày, nơi, số người hoặc yêu cầu tương ứng. 查 là tra, 找到 nhấn đã tìm thấy kết quả. 名 đếm người trong thông báo trang trọng; không thay tên 名字. Phân biệt thông tin có trong văn bản với suy đoán, đặc biệt khi không có giá hay giờ kết thúc.
请查活动信息，找到日期和地点。|Qǐng chá huódòng xìnxī, zhǎodào rìqī hé dìdiǎn.|Hãy tra thông tin hoạt động, tìm ngày và địa điểm.
内容：星期六上午十点在图书馆见面。|Nèiróng: xīngqīliù shàngwǔ shí diǎn zài túshūguǎn jiànmiàn.|Nội dung: gặp ở thư viện lúc 10 giờ sáng thứ bảy.
报名人数是二十名。要求：提前十分钟到。|Bào míng rénshù shì èrshí míng. Yāoqiú: tíqián shí fēnzhōng dào.|Số người đăng ký là hai mươi. Yêu cầu: đến sớm mười phút.
我找到信息了，九点五十分到。|Wǒ zhǎodào xìnxī le, jiǔ diǎn wǔshí fēn dào.|Tôi tìm được thông tin rồi, đến lúc 9 giờ 50.
Ẩn bản dịch, ghi lại ba dữ kiện và tính giờ cần đến. Viết rõ “không nêu” cho chi phí vì văn bản không có giá.
---
Nghe thông tin cá nhân
听力|tīnglì|kỹ năng nghe;重点|zhòngdiǎn|điểm chính;姓名|xìngmíng|họ tên;年龄|niánlíng|tuổi;职业|zhíyè|nghề nghiệp;国籍|guójí|quốc tịch;重复|chóngfù|lặp lại;慢|màn|chậm;记录|jìlù|ghi lại;核对|héduì|đối chiếu
Trước khi nghe, chọn mục tiêu ghi: họ tên, tuổi, quốc tịch, nghề. Lượt đầu lấy ý chính, lượt sau核对 số và tên. Không cần nghe mọi chữ mới hiểu. Nếu không có giọng tiếng Trung, dùng bản đọc: ẩn nghĩa/pinyin rồi đọc một lượt và ghi nhớ thông tin; đó là luyện đọc thay thế, không gọi là điểm nghe. Xin nói lại bằng 请重复一次 hoặc 请慢一点儿说.
听力练习的重点是姓名、年龄、职业和国籍。|Tīnglì liànxí de zhòngdiǎn shì xìngmíng, niánlíng, zhíyè hé guójí.|Trọng tâm bài luyện nghe là họ tên, tuổi, nghề và quốc tịch.
我叫林安，今年二十岁，是越南人，在医院做护士。|Wǒ jiào Lín Ān, jīnnián èrshí suì, shì Yuènán rén, zài yīyuàn zuò hùshi.|Tôi tên Lâm An, năm nay hai mươi tuổi, là người Việt, làm y tá ở bệnh viện.
请慢一点儿说，请重复一次。我想记录。|Qǐng màn yīdiǎnr shuō, qǐng chóngfù yī cì. Wǒ xiǎng jìlù.|Xin nói chậm một chút, lặp lại một lần. Tôi muốn ghi lại.
好，请核对信息。|Hǎo, qǐng héduì xìnxī.|Được, hãy đối chiếu thông tin.
Nghe lượt giới thiệu hai lần nếu có giọng, ghi 4 mục rồi mở bản dịch đối chiếu. Chú giải: 练习 liànxí = luyện tập, sẽ gặp ở tuần 23; 核对 đọc héduì.
---
Nghe lịch và địa điểm
改到|gǎi dào|đổi sang (thời điểm, nơi);原来|yuánlái|ban đầu, vốn;新的|xīn de|cái mới, mới;集合|jíhé|tập trung;门口|ménkǒu|cổng, cửa ra vào;提醒|tíxǐng|nhắc;带上|dài shang|mang theo;不要|bù yào|đừng, không lấy;迟到|chídào|đến muộn;确认|quèrèn|xác nhận
Khi nghe đổi lịch, tách thông tin ban đầu với thông tin mới; đừng ghi con số nghe đầu tiên rồi dừng. 改到 báo mốc thay thế; 集合 là tập trung nhóm, không nhất thiết bắt đầu hoạt động ngay. 听到 不要 phải giữ nghĩa phủ định. Sau khi ghi, nhắc lại ngày/giờ/nơi mới để xác nhận; bản đọc luôn có sẵn khi thiếu giọng.
原来三点集合，现在改到四点。|Yuánlái sān diǎn jíhé, xiànzài gǎi dào sì diǎn.|Ban đầu tập trung ba giờ, nay đổi sang bốn giờ.
新的地点是学校门口，对吗？|Xīn de dìdiǎn shì xuéxiào ménkǒu, duì ma?|Địa điểm mới là cổng trường, đúng không?
对。提醒你带上票，不要迟到。|Duì. Tíxǐng nǐ dài shang piào, bù yào chídào.|Đúng. Nhắc bạn mang vé, đừng đến muộn.
收到，我确认：四点，学校门口。|Shōudào, wǒ quèrèn: sì diǎn, xuéxiào ménkǒu.|Đã nhận, tôi xác nhận: bốn giờ, cổng trường.
Ghi hai cột lịch cũ/lịch mới khi nghe hoặc đọc. Sau đó không nhìn văn bản, nhắc ba thông tin cuối cùng và vật cần mang.
---
Nghe rồi chọn hành động
建议|jiànyì|gợi ý, đề nghị;应该|yīnggāi|nên;先别|xiān bié|khoan hãy;等到|děng dào|đợi đến;安全|ānquán|an toàn;急|jí|vội, gấp;办法|bànfǎ|cách, biện pháp;选择|xuǎnzé|lựa chọn;合适|héshì|vừa, phù hợp;明白|míngbai|hiểu
Nghe để làm việc cần nhận ra động từ và từ phủ định, không chỉ danh từ nổi bật. 先别 là khoan làm, không phải làm ngay. 等到…再… là chờ đến mốc rồi mới làm. 应该 là nên, 建议 là gợi ý; trong bài chỉ chọn hành động giao tiếp/đi lại theo văn bản. Không dùng bài nghe để thay hướng dẫn an toàn thực tế.
我建议先别出门，外面下雨。|Wǒ jiànyì xiān bié chū mén, wàimiàn xià yǔ.|Tôi gợi ý khoan ra khỏi nhà, bên ngoài đang mưa.
我们应该等到几点？|Wǒmen yīnggāi děng dào jǐ diǎn?|Mình nên đợi đến mấy giờ?
别急，等到三点再选择合适的办法。安全很重要。|Bié jí, děng dào sān diǎn zài xuǎnzé héshì de bànfǎ. Ānquán hěn zhòngyào.|Đừng vội, chờ đến ba giờ rồi chọn cách phù hợp. An toàn quan trọng.
明白，我先在这里等。|Míngbai, wǒ xiān zài zhèlǐ děng.|Hiểu rồi, tôi đợi ở đây trước.
Nghe hoặc đọc, ghi hành động cần làm và việc chưa nên làm. Tự thay mốc giờ rồi cho người khác nhắc lại để kiểm tra hiểu.
---
Ôn lỗi thường gặp
错误|cuòwù|lỗi;正确|zhèngquè|đúng, chính xác;区别|qūbié|sự khác biệt;声调|shēngdiào|thanh điệu;语序|yǔxù|trật tự từ;意思|yìsi|ý nghĩa;练习|liànxí|luyện tập;检查|jiǎnchá|kiểm tra;进步|jìnbù|tiến bộ;继续|jìxù|tiếp tục
Nhóm lỗi để ôn có mục tiêu: thanh điệu, từ dễ nhầm, trật tự câu và nghĩa. Đối chiếu 没有/不, 在/再, 二/两, 了/过, 会/能/可以 qua tình huống đã học. Không chỉ đọc đáp án: nói vì sao sai rồi tạo câu khác. Tiến bộ là dùng được trong ngữ cảnh; số từ đã gặp không tự đồng nghĩa thành thạo.
练习以后，请检查错误。|Liànxí yǐhòu, qǐng jiǎnchá cuòwù.|Sau khi luyện, hãy kiểm tra lỗi.
我想知道正确的语序和声调。|Wǒ xiǎng zhīdào zhèngquè de yǔxù hé shēngdiào.|Tôi muốn biết trật tự từ và thanh điệu đúng.
“不”和“没有”的意思有区别。|“Bù” hé “méiyǒu” de yìsi yǒu qūbié.|“不” và “没有” có nghĩa khác nhau.
你有进步，请继续练习。|Nǐ yǒu jìnbù, qǐng jìxù liànxí.|Bạn có tiến bộ, hãy tiếp tục luyện.
Chọn ba lỗi từ kết quả quiz, viết câu sửa và một câu mới cho mỗi lỗi. Chú giải: 知道 zhīdào = biết thông tin; không đồng nhất với 认识 biết người.
---
Hội thoại nhiều chủ đề
话题|huàtí|chủ đề;换|huàn|đổi;比如|bǐrú|ví dụ như;除了|chúle|ngoài;还有|hái yǒu|còn có;兴趣|xìngqù|hứng thú;经历|jīnglì|trải nghiệm;互相|hùxiāng|lẫn nhau;回答|huídá|trả lời;提问|tí wèn|đặt câu hỏi
Chuyển chủ đề có cầu nối: nói sở thích rồi hỏi trải nghiệm liên quan. 比如 mở ví dụ; 除了…还有… bổ sung thông tin trong mẫu đơn giản này. 互相 nhấn hai bên cùng trao đổi, đừng biến hội thoại thành độc thoại. Mỗi lượt trả lời thêm một chi tiết rồi hỏi lại, giữ nội dung trong vốn đã học.
我们换一个话题吧，比如兴趣和经历。|Wǒmen huàn yī gè huàtí ba, bǐrú xìngqù hé jīnglì.|Mình đổi chủ đề nhé, như hứng thú và trải nghiệm.
除了看书，我还有别的爱好：旅行。|Chúle kàn shū, wǒ hái yǒu biéde àihào: lǚxíng.|Ngoài đọc sách, tôi còn sở thích khác: du lịch.
你去过哪里？我们互相提问吧。|Nǐ qù guo nǎlǐ? Wǒmen hùxiāng tí wèn ba.|Bạn từng đi đâu? Mình đặt câu hỏi cho nhau nhé.
我先回答，再问你。我去过北京。|Wǒ xiān huídá, zài wèn nǐ. Wǒ qù guo Běijīng.|Tôi trả lời trước rồi hỏi bạn. Tôi từng đến Bắc Kinh.
Tạo 8–10 lượt qua ba chủ đề: bản thân, ăn uống, đi lại. Mỗi bên ít nhất ba lượt; có một câu chuyển chủ đề và một câu hỏi tiếp.
---
Chuẩn bị giới thiệu mở rộng
开头|kāitóu|phần mở đầu;结尾|jiéwěi|phần kết;主要|zhǔyào|chính, chủ yếu;简单|jiǎndān|đơn giản;详细|xiángxì|chi tiết;自然|zìrán|tự nhiên;紧张|jǐnzhāng|căng thẳng;信心|xìnxīn|tự tin, lòng tin;准备|zhǔnbèi|chuẩn bị;介绍|jièshào|giới thiệu
Chuẩn bị giới thiệu 3–5 phút bằng dàn ý thay vì chép nguyên đoạn. Mở chào và mục đích; thân gồm bản thân, gia đình, sinh hoạt, sở thích và một trải nghiệm; kết mời hỏi. 简单 không đồng nghĩa sơ sài: chọn chi tiết liên quan. Khi căng thẳng, dùng câu ngắn và nghỉ giữa ý; ứng dụng không đo độ tự nhiên hay phát âm tự động.
你的介绍准备好了吗？|Nǐ de jièshào zhǔnbèi hǎo le ma?|Bạn chuẩn bị xong phần giới thiệu chưa?
开头很简单，主要内容比较详细。|Kāitóu hěn jiǎndān, zhǔyào nèiróng bǐjiào xiángxì.|Mở đầu đơn giản, nội dung chính khá chi tiết.
结尾自然吗？我有点儿紧张。|Jiéwěi zìrán ma? Wǒ yǒudiǎnr jǐnzhāng.|Kết bài có tự nhiên không? Tôi hơi căng thẳng.
多练习，你会有信心。|Duō liànxí, nǐ huì yǒu xìnxīn.|Luyện nhiều, bạn sẽ tự tin.
Nói theo dàn ý 3–5 phút, tự ghi âm bên ngoài nếu muốn. Chú giải: 比较 bǐjiào = khá/tương đối; 多 duō trước động từ ở 多练习 = làm nhiều hơn.
---
Tổng ôn phát âm và mẫu câu
声调|shēngdiào|thanh điệu;区别|qūbié|sự khác biệt;正确|zhèngquè|đúng, chính xác;语序|yǔxù|trật tự từ;意思|yìsi|ý nghĩa;检查|jiǎnchá|kiểm tra;练习|liànxí|luyện tập;继续|jìxù|tiếp tục
Ôn theo bằng chứng từ lỗi của mình: chọn 5 từ có thanh khó và 5 mẫu câu hay nhầm, đọc/nói rồi tự đối chiếu. Tập trung nǐ hǎo, yī/bù trong ngữ cảnh, âm ü và bật hơi. Nhắc lại 是 + danh từ, 在 + nơi, 没有 + sở hữu, 先…再…, 比 và trải nghiệm 过. Không tăng tốc để che chỗ chưa chắc; sơ đồ chỉ minh họa, không đo giọng.
请检查声调和语序。|Qǐng jiǎnchá shēngdiào hé yǔxù.|Hãy kiểm tra thanh điệu và trật tự từ.
我知道“在”和“再”的意思有区别。|Wǒ zhīdào “zài” hé “zài” de yìsi yǒu qūbié.|Tôi biết nghĩa của “在” và “再” có khác biệt.
这句话正确吗？|Zhè jù huà zhèngquè ma?|Câu này đúng không?
正确。我们继续练习吧。|Zhèngquè. Wǒmen jìxù liànxí ba.|Đúng. Mình tiếp tục luyện nhé.
Lập bảng 5 lỗi → ví dụ sửa → câu mới. Đọc lại giới thiệu đầu khóa để tự nhận ra tiến bộ mà không tự gán điểm phát âm.
---
Bài đọc, viết và hội thoại cuối khóa
内容|nèiróng|nội dung;段落|duànluò|đoạn văn;经历|jīnglì|trải nghiệm;计划|jìhuà|kế hoạch;清楚|qīngchu|rõ ràng;自然|zìrán|tự nhiên;回答|huídá|trả lời;提问|tí wèn|đặt câu hỏi
Hồ sơ cuối khóa gồm một bài đọc ngắn, đoạn viết 8–10 câu và hội thoại có chuẩn bị 3–5 phút. Đọc để tìm ngày/giờ/nơi; viết nối ý và soát từ; nói có hỏi đáp, không chỉ đọc bài viết. Rubric tự đánh giá theo mức 0 cần hỗ trợ, 1 làm được một phần, 2 làm độc lập. Điểm quiz chỉ phản ánh câu có đáp án, không thay đánh giá nói/viết.
这个段落的内容很清楚。|Zhège duànluò de nèiróng hěn qīngchu.|Nội dung đoạn văn này rõ ràng.
我写以前的经历和周末的计划。|Wǒ xiě yǐqián de jīnglì hé zhōumò de jìhuà.|Tôi viết trải nghiệm trước đây và kế hoạch cuối tuần.
我们互相提问、回答，好吗？|Wǒmen hùxiāng tí wèn, huídá, hǎo ma?|Mình hỏi và trả lời nhau nhé?
好。先准备，再自然地说。|Hǎo. Xiān zhǔnbèi, zài zìrán de shuō.|Được. Chuẩn bị trước rồi nói tự nhiên.
Đọc đoạn bổ sung; viết 8–10 câu về mình và một kế hoạch; nói 3–5 phút có 5 câu hỏi đáp. Chú giải: 地 de nối cách thức với hành động trong 自然地说.
---
Tự đánh giá và lập kế hoạch tiếp
进步|jìnbù|tiến bộ;信心|xìnxīn|tự tin, lòng tin;目标|mùbiāo|mục tiêu;复习|fùxí|ôn tập;坚持|jiānchí|kiên trì;每天|měitiān|mỗi ngày;计划|jìhuà|kế hoạch;继续|jìxù|tiếp tục
Tự đánh giá bằng việc cụ thể: có thể tự giới thiệu, hỏi đường, gọi món, tìm thông tin trong đoạn và viết tin hẹn không? Ghi một ví dụ làm được và một điểm cần hỗ trợ cho từng kỹ năng. Đặt mục tiêu hai tuần tới với hoạt động, tần suất và bằng chứng; ví dụ mỗi ngày ôn đến hạn, mỗi tuần viết hai đoạn. Hoàn thành khóa không phải chứng nhận trình độ hay cam kết thông thạo.
你觉得自己有什么进步？|Nǐ juéde zìjǐ yǒu shénme jìnbù?|Bạn thấy mình có tiến bộ gì?
我能介绍自己，也更有信心。|Wǒ néng jièshào zìjǐ, yě gèng yǒu xìnxīn.|Tôi có thể giới thiệu bản thân và tự tin hơn.
你的新目标和计划是什么？|Nǐ de xīn mùbiāo hé jìhuà shì shénme?|Mục tiêu mới và kế hoạch của bạn là gì?
每天复习，坚持写日记，继续学习中文。|Měitiān fùxí, jiānchí xiě rìjì, jìxù xuéxí Zhōngwén.|Mỗi ngày ôn tập, kiên trì viết nhật ký, tiếp tục học tiếng Trung.
Tự chấm rubric 0/1/2 cho đọc, nói, viết và tương tác; mỗi mục kèm bằng chứng. Viết kế hoạch hai tuần tới, lưu cùng bản sao tiến độ.
'''

READINGS = {
54: ('我叫安，是越南人。我以前在学校学习，现在在公司工作。每天早上六点起床，七点吃早饭，然后坐地铁去上班。昨天我和朋友一起去公园，也在饭店吃了面条。我去过北京，但是没有去过上海。我觉得这个城市比以前更安静。周末我想在家看书，也想给妈妈打电话。',
"Wǒ jiào Ān, shì Yuènán rén. Wǒ yǐqián zài xuéxiào xuéxí, xiànzài zài gōngsī gōngzuò. Měitiān zǎoshang liù diǎn qǐchuáng, qī diǎn chī zǎofàn, ránhòu zuò dìtiě qù shàngbān. Zuótiān wǒ hé péngyou yīqǐ qù gōngyuán, yě zài fàndiàn chī le miàntiáo. Wǒ qù guo Běijīng, dànshì méiyǒu qù guo Shànghǎi. Wǒ juéde zhège chéngshì bǐ yǐqián gèng ānjìng. Zhōumò wǒ xiǎng zài jiā kàn shū, yě xiǎng gěi māma dǎ diànhuà.",
'Tôi tên An, là người Việt. Trước đây tôi học ở trường, nay làm ở công ty. Mỗi sáng dậy sáu giờ, ăn sáng bảy giờ rồi đi tàu điện ngầm đi làm. Hôm qua tôi đi công viên với bạn, cũng ăn mì ở nhà hàng. Tôi từng đến Bắc Kinh nhưng chưa đến Thượng Hải. Tôi thấy thành phố này yên tĩnh hơn trước. Cuối tuần tôi muốn đọc sách ở nhà và gọi cho mẹ.'),
71: ('通知：星期六上午九点在学校门口集合。我们先坐地铁去博物馆，再去饭店吃午饭。成人票价四十元，儿童半价。请提前十分钟到，带上水和雨伞。如果下雨，我们就留在图书馆看书。下午四点回家。想参加的同学，请在星期五以前报名。',
"Tōngzhī: xīngqīliù shàngwǔ jiǔ diǎn zài xuéxiào ménkǒu jíhé. Wǒmen xiān zuò dìtiě qù bówùguǎn, zài qù fàndiàn chī wǔfàn. Chéngrén piàojià sìshí yuán, értóng bànjià. Qǐng tíqián shí fēnzhōng dào, dài shang shuǐ hé yǔsǎn. Rúguǒ xià yǔ, wǒmen jiù liú zài túshūguǎn kàn shū. Xiàwǔ sì diǎn huí jiā. Xiǎng cānjiā de tóngxué, qǐng zài xīngqīwǔ yǐqián bào míng.",
'Thông báo: thứ bảy 9 giờ sáng tập trung ở cổng trường. Đi tàu điện ngầm tới bảo tàng trước, rồi ăn trưa ở nhà hàng. Vé người lớn 40 tệ, trẻ em nửa giá. Hãy đến sớm 10 phút, mang nước và ô. Nếu mưa thì ở thư viện đọc sách. Chiều 4 giờ về nhà. Bạn học muốn tham gia hãy đăng ký trước thứ sáu.')
}
