# Trạng thái tính năng (kiểm tra ngày 2026-12-22 trên Linux x86-64, CPU)

## Đã làm và đã chạy kiểm thử
- API: health, tags, models, model info, load/unload, chat, generate, v1/chat/completions, v1/models, SSE.
- llama.cpp thật (build từ source): nạp model, chat, stream, đổi model, unload, báo lỗi tràn context,
  4 request đồng thời. Model thử có trọng số ngẫu nhiên nên chỉ kiểm tra đường ống, không kiểm tra chất lượng.
- Lùi từ GPU về CPU: thử bằng lỗi GPU giả lập (máy không có GPU).
- Agent: đề xuất và duyệt ghi file, sao lưu, chặn đường dẫn ngoài workspace, vòng sửa lỗi rồi chạy pytest thật.
  Các quyết định của model trong những test này là kịch bản giả (mock).
- Bộ nhớ SQLite (lưu lại sau khi mở lại, tìm, xóa, che một số mẫu secret), định tuyến skill.
- APK: manifest binary, DEX, tìm class/method, phát hiện cấu hình rủi ro, báo cáo Markdown, JADX 1.5.1,
  trên một APK nhỏ tự build.
- CLI: doctor, server --background, models, use, chat, status, analyze, stop.
- Web UI: mở bằng Chromium (desktop và 390px), gửi chat, phân tích APK, chuyển các tab, không có lỗi console.
- Python 3.11: cài sạch từ ZIP và chạy test.

## Có code nhưng CHƯA kiểm thử
- Windows 10/11 và Android Termux: chưa chạy. Script PowerShell và Termux chưa được thực thi.
- GPU thật. Model GGUF thật (chất lượng trả lời, tool calling, tốc độ).
- Tải model qua /api/pull, `phedev pull` (chỉ test phần kiểm tra đầu vào).
- /api/embeddings với model embedding. NDJSON. Lệnh npm/cargo/gradle của agent.

## Làm một phần so với đặc tả
- 170 skill: nội dung mỗi skill khác nhau nhưng NGẮN (vài bước, một lỗi hay gặp, một cách kiểm chứng).
  `prompts/`, `examples/`, `references/` được sinh từ cùng dữ liệu. Nên mở rộng skill bạn dùng nhiều.
- Nhận diện ý định và chọn skill theo từ khóa; không có module planner/reasoning riêng.
- Tìm kiếm bộ nhớ theo từ khóa, chưa dùng embedding; chưa tự tóm tắt context.
- APK: resources/assets chỉ liệt kê tên, chưa giải mã resources.arsc; Smali cần bạn tự xuất bằng
  baksmali/apktool; phân tích Java/Kotlin bằng vài luật regex, không tìm được lỗi logic nói chung.
- Web UI: skill và cấu hình chỉ xem, sửa bằng file/CLI; highlight code cơ bản; monitoring làm mới bằng nút.
- Đề xuất ghi file đang chờ duyệt mất khi server khởi động lại.

## Chưa có
- TLS, nhiều người dùng, sandbox hệ điều hành cho việc chạy test, giới hạn RAM/VRAM cứng
  (chỉ kiểm tra RAM trống trước khi nạp và đặt context/batch/số layer).
