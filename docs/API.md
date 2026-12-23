# API

Base `http://127.0.0.1:11500`. Khi đặt `api_key`, gửi `Authorization: Bearer KEY` hoặc `X-API-Key`.
Schema đầy đủ: `/openapi.json`.

| Method | Path | Body / ghi chú |
|---|---|---|
| GET | /health | trạng thái |
| GET | /api/tags, /api/models, /v1/models | danh sách GGUF |
| GET | /api/model/info | model đang nạp |
| POST | /api/load, /api/unload | `{"model": "tên"}` |
| POST | /api/chat | `{"model","messages","stream","session_id","options"}` |
| POST | /api/generate | `{"prompt","system","stream","options"}` |
| POST | /api/pull | `{"name": "hf:owner/repo/file.gguf", "category", "confirm": false}` |
| POST | /api/embeddings | `{"input": "..."}`; cần model embedding, tên file chứa `embed` |
| POST | /v1/chat/completions | kiểu OpenAI, `stream` mặc định false |
| POST | /api/agent/run | `{"task","workspace","allow_write","allow_exec","model"}` |
| POST | /api/agent/approve | `{"id"}` duyệt một đề xuất ghi file |
| GET | /api/project, /api/project/file | xem workspace |
| GET/POST/DELETE | /api/memory | xem, thêm, xóa |
| GET | /api/skills, /api/skills/{name} | |
| POST | /api/apk/analyze?name=a.apk&decompile=false | body là bytes của APK |
| GET | /api/monitor, /api/logs, /api/settings | |
| POST | /api/shutdown | dùng bởi `phedev stop` |

`/api/chat` và `/api/generate` mặc định stream bằng SSE (`data: {...}`), kết thúc `data: [DONE]`.
Gửi `Accept: application/x-ndjson` để nhận NDJSON. Đây không phải bản sao đầy đủ của API Ollama.

```bash
curl http://127.0.0.1:11500/v1/chat/completions -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Xin chào"}]}'
```
