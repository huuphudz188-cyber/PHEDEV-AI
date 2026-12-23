# PHEDEV AI VIP 3.0

Máy chủ AI tự host chạy model GGUF qua `llama-server` của llama.cpp, có bộ nhớ SQLite, phân tích APK tĩnh, Web UI và CLI. Trạng thái từng tính năng: [docs/STATUS.md](docs/STATUS.md).

> **⚠️ Lưu ý:** Dự án hiện tại chỉ là **bản demo mã nguồn mở** — chưa có hệ thống agents hay kiến trúc hiện đại, và hiện vẫn còn lỗi ở tính năng đọc file (`read file`).
> có thể xài miễn phí , hãy giúp tôi cải tiến nó
> chúc mọi người 1 ngày vui vẻ
> chủ yếu là skill ngắn nhưng mong mọi người nâng cấp
> nó rất là lỏ 

## Cài đặt
**Windows (PowerShell, Python 3.11+)**
1. Tải bản Windows của llama.cpp tại https://github.com và giải nén.
2. `powershell -ExecutionPolicy Bypass -File scripts\windows\install.ps1`
3. `.\.venv\Scripts\phedev.exe config llama_server C:\llama\llama-server.exe`
4. Chép file `.gguf` vào `models\<coding|general|reasoning|android|lightweight>\`
5. `powershell -ExecutionPolicy Bypass -File scripts\windows\start.ps1`, mở http://127.0.0.1:11500

**Android (Termux)**: `bash scripts/android/install.sh` rồi `bash scripts/android/start.sh`.

**Linux**: `python3 -m venv .venv && .venv/bin/pip install -e '.[test]'`, cần `llama-server` trong PATH.

Giữ nguyên thư mục dự án (cài kiểu `-e`), vì `web/`, `prompts/`, `models/`, `data/` nằm cạnh package.
Trên Linux/Termux có thể gọi `.venv/bin/phedev`; trên Windows là `.\.venv\Scripts\phedev.exe`.

## CLI
`phedev` (AI Agents CLI Studio: mặc định Agent mode, gõ `/help` để xem toàn bộ slash command, `/mode chat` để chuyển Chat),
`agent "task" [--path DIR] [--write] [--exec]`, `chat ["prompt"]`,
`server [--background]`, `stop`, `status`, `models`,
`pull hf:owner/repo/file.gguf` (hỏi trước khi tải, có progress bar), `use MODEL`,
`skills [mô tả] [--inspect NAME]`, `analyze app.apk -o report.md [--jadx]`,
`project [THƯ_MỤC] [--task "..."] [--write] [--exec]`, `config [KEY VALUE]`, `doctor`.
Dùng `--no-color` để tắt màu ANSI hoặc `--color` để bật.

## Lưu ý
- **Trạng thái phát triển:** Đây mới chỉ là bản demo mã nguồn mở, chưa hoàn thiện hệ thống agents hay các hệ thống hiện đại.
- **Lỗi hiện tại:** Tính năng đọc file (`read file`) đang gặp lỗi và chưa hoạt động ổn định.
- nó khá là lỏ

## Cấu hình
`phedev config KEY VALUE` hoặc biến môi trường `PHEDEV_<KEY>`. Khóa thường dùng: `llama_server`, `context`,
`batch`, `threads`, `parallel`, `gpu_layers` (-1: thử GPU rồi lùi về CPU; 0: chỉ CPU), `workspace`, `jadx`,
`api_key`, `host`, `port`. Agent chỉ làm việc trong `workspace` (mặc định `data/workspace`).

## Bảo mật
- Mặc định chỉ nghe `127.0.0.1`. Muốn nghe ra ngoài phải đặt `api_key` từ 16 ký tự. Không có TLS:
  chỉ dùng trong LAN tin cậy hoặc sau reverse proxy có TLS.
- Ghi file và chạy test chỉ khi bạn bật quyền cho từng lượt. File cũ được sao lưu vào `data/backups/`.
- **Chạy test là chạy code của project, không có sandbox hệ điều hành.** Chỉ bật với project bạn tin cậy.
- Che secret chỉ nhận một số mẫu phổ biến; đừng dán mật khẩu vào chat.
- Chỉ phân tích APK bạn có quyền kiểm tra.

## Kiểm thử
`python -m pytest -q tests` — `test_mock.py` dùng engine giả; `test_apk.py` phân tích APK thật;
`test_real_inference.py` chạy llama.cpp thật với model trọng số ngẫu nhiên (đặt `PHEDEV_TEST_LLAMA` nếu
`llama-server` không nằm trong PATH).

## Build ZIP
`python scripts/package.py`
