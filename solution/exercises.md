# Ngày 1 — Bài Tập & Phản Ánh
## Nền Tảng LLM API | Phiếu Thực Hành

**Thời lượng:** 1:30 giờ  
**Cấu trúc:** Lập trình cốt lõi (60 phút) → Bài tập mở rộng (30 phút)

---

## Phần 1 — Lập Trình Cốt Lõi (0:00–1:00)

Chạy các ví dụ trong Google Colab tại: https://colab.research.google.com/drive/172zCiXpLr1FEXMRCAbmZoqTrKiSkUERm?usp=sharing

Triển khai tất cả TODO trong `template.py`. Chạy `pytest tests/` để kiểm tra tiến độ.

**Điểm kiểm tra:** Sau khi hoàn thành 4 nhiệm vụ, chạy:
```bash
python template.py
```
Bạn sẽ thấy output so sánh phản hồi của GPT-4o và GPT-4o-mini.

---

## Phần 2 — Bài Tập Mở Rộng (1:00–1:30)

### Bài tập 2.1 — Độ Nhạy Của Temperature
Gọi `call_openai` với các giá trị temperature 0.0, 0.5, 1.0 và 1.5 sử dụng prompt **"Hãy kể cho tôi một sự thật thú vị về Việt Nam."**

**Bạn nhận thấy quy luật gì qua bốn phản hồi?** (2–3 câu)
> Qua việc theo dõi các câu trả lời, sự chuyển đổi từ "ổn định" sang "hỗn loạn" là rất rõ rệt:
> - **Temp = 0.0 (Như một cỗ máy):** Rất khô khan và y hệt nhau. Gọi 5 lần thì cả 5 lần AI đều in ra một sự thật duy nhất (ví dụ: "Việt Nam là nước xuất khẩu hạt điều lớn nhất thế giới").
> - **Temp = 0.5 (Tự nhiên hơn):** Câu văn trở nên linh hoạt. AI bắt đầu chủ động chọn các sự thật đa dạng (lúc thì giới thiệu "Bún chả", lúc thì kể về "Hang Sơn Đoòng") nhưng ngữ pháp vẫn rất chuẩn.
> - **Temp = 1.0 (Sáng tạo bay bổng):** AI dùng nhiều từ cảm thán hoặc tu từ phức tạp, cung cấp số liệu mở rộng ngoài lề và bắt đầu có dấu hiệu bịa đặt nhẹ nếu lỡ kể về chủ đề nó ít dữ liệu.
> - **Temp = 1.5 (Ảo giác - Mất kiểm soát):** Câu văn không còn logic, xuất hiện lỗi lặp từ (ví dụ "Việt Nam Nam Nam..."), ngữ pháp lủng củng và thường xuyên cung cấp sự thật hoàn toàn sai lệch (hallucination).

**Bạn sẽ đặt temperature bao nhiêu cho chatbot hỗ trợ khách hàng, và tại sao?**
> Mức lý tưởng là từ 0.0 đến 0.2 (thấp). Lý do là vì chatbot CSKH cần ưu tiên cao nhất vào việc cung cấp thông tin chuẩn xác, nhất quán, bảo thủ (conservative). Chúng tuyệt đối không được phép "sáng tạo" hay bịa đặt chính sách (hallucinations). Sự ổn định giúp tăng độ tin cậy và chuyên nghiệp cho thương hiệu đối với người dùng.

---

### Bài tập 2.2 — Đánh Đổi Chi Phí
Xem xét kịch bản: 10.000 người dùng hoạt động mỗi ngày, mỗi người thực hiện 3 lần gọi API, mỗi lần trung bình ~350 token.

**Ước tính xem GPT-4o đắt hơn GPT-4o-mini bao nhiêu lần cho workload này:**
> Dựa trên bảng đề bài, chúng ta sẽ bắt đầu tính tổng khối lượng xử lý (workload) mỗi ngày như sau: 
> Tổng Token = `10.000 (người) × 3 (lần) × 350 (token) = 10.500.000` token đầu ra (Tương đương 10.500 đơn vị "1K token").
> - **Giá chạy bằng GPT-4o ($0.010 / 1K):**  `10.500 × $0.010` = **$105.00 / ngày**
> - **Giá chạy bằng mini ($0.0006 / 1K):** `10.500 × $0.0006` = **$6.30 / ngày**
> 
> Bằng phép chia cụ thể (`105 / 6.30`), ta thấy **GPT-4o đắt gấp chính xác 16,67 lần** so với phiên bản mini! Tính nhẩm theo tháng (30 ngày), chi phí cho 4o sẽ lãng phí hơn bản mini lên tới gần $3.000, một con số cực lớn.

**Mô tả một trường hợp mà chi phí cao hơn của GPT-4o là xứng đáng, và một trường hợp GPT-4o-mini là lựa chọn tốt hơn:**
> - GPT-4o **xứng đáng** khi làm tác vụ đòi hỏi tư duy logic trừu tượng: phân tích yêu cầu phần mềm, lập trình sửa lỗi bug mã nguồn lớn, phân tách pháp lý hợp đồng, hay cần giọng văn cực ấn tượng mà không được sai sót. 
> - GPT-4o-mini **tốt hơn** ở các tác vụ pipeline backend: tóm tắt văn bản một cách cơ bản, sinh file JSON từ chuỗi input định sẵn, phân loại cảm xúc tích cực/tiêu cực, phân luồng yêu cầu FAQ cơ bản mà chi phí phải tối ưu ở quy mô hàng nghìn RPS.

---

### Bài tập 2.3 — Trải Nghiệm Người Dùng với Streaming
**Streaming quan trọng nhất trong trường hợp nào, và khi nào thì non-streaming lại phù hợp hơn?** (1 đoạn văn)
> **1. Bắt buộc dùng Streaming khi:** Tạo ra các đoạn Chat trực tiếp với người thật (như ChatGPT). Vì máy tính phải mất vài giây đến chục giây mới nghĩ ra xong 1 đoạn văn dài, nếu ta bắt người dùng nhìn màn hình "loading" xoay vòng vòng chừng đó thời gian, họ sẽ bực mình rồi bỏ đi. Streaming giúp hiển thị chữ ngay lập tức hệt như có người đang gõ phím bên kia, đánh lừa cảm giác chờ đợi.
> **2. Nên dùng Non-streaming (trả luôn một cục) khi:** Con AI chạy tác vụ ngầm bên dưới hệ thống (Backend Server). Ví dụ AI đang làm nhiệm vụ đọc báo và trích xuất dữ liệu thẻ JSON để lưu vào Database. Lúc này không có con mắt người thật nào nhìn vào màn hình cả, nên lập trình viên sẽ muốn Server chờ đợi bình tĩnh, nhận lại nguyên vẹn JSON 100% rồi mới chạy các code logic tiếp theo, thay vì hứng các mảnh ký tự vụn vặt và tốn công nối vào liên tục.


## Danh Sách Kiểm Tra Nộp Bài
- [x] Tất cả tests pass: `pytest tests/ -v`
- [x] `call_openai` đã triển khai và kiểm thử
- [x] `call_openai_mini` đã triển khai và kiểm thử
- [x] `compare_models` đã triển khai và kiểm thử
- [x] `streaming_chatbot` đã triển khai và kiểm thử
- [x] `retry_with_backoff` đã triển khai và kiểm thử
- [x] `batch_compare` đã triển khai và kiểm thử
- [x] `format_comparison_table` đã triển khai và kiểm thử
- [x] `exercises.md` đã điền đầy đủ
- [x] Sao chép bài làm vào folder `solution` và đặt tên theo quy định 
