# Xử lý lỗi

| Thông báo | Cách xử lý |
|---|---|
| llama-server not found | `phedev config llama_server <đường dẫn>` rồi khởi động lại server |
| llama-server exited | Xem `data/logs/llama-server.log`; thử `gpu_layers 0` và giảm `context` |
| Not enough free RAM | Dùng model nhỏ hơn hoặc quantization thấp hơn |
| Prompt does not fit the context | Rút ngắn prompt hoặc tăng `context` |
| Server is busy | Đợi, hoặc tăng `parallel` nếu đủ RAM |
| Server is not running | `phedev server` |
| Path must be inside the configured workspace | `phedev config workspace <thư mục>` |
| Termux: pip lỗi khi build pydantic-core | `pkg install rust binutils`, chạy lại |
| Termux bị tắt khi chạy nền | `termux-wake-lock`, bỏ tối ưu pin cho Termux |
| JADX not found | Cài JADX (cần Java), `phedev config jadx <đường dẫn jadx hoặc jadx.bat>` |
| Agent báo "no JSON action object found" | Câu trả lời bị cắt hoặc model quá yếu: tăng `max_tokens` (mặc định 1024, cần lớn hơn khi ghi file dài) và `context`, hoặc dùng model tốt hơn |
