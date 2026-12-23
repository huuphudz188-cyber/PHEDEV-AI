# Kiến trúc

```
CLI / Web UI ──HTTP/SSE──> FastAPI (server/app.py)
                             ├─ LlamaEngine (engine/) ──HTTP──> llama-server (tiến trình con)
                             ├─ PhedevBrain (agent/) ─> SkillRegistry, Workspace, Memory
                             ├─ AndroidLab (android_lab/: axml, dex, inspector)
                             └─ Memory (SQLite)
```

Tên trong đặc tả được gộp như sau:
- ModelLoader, ContextManager, TokenManager, StreamingEngine, GPUManager, InferenceScheduler: các method của `LlamaEngine`.
- ModelManager và model router: `engine/models.py`.
- IntentDetector, TaskPlanner, ReasoningEngine, ContextBuilder, ToolExecutor, ResultVerifier, ResponseGenerator:
  trong `agent/brain.py` và `tools/workspace.py`. Lập kế hoạch và suy luận do model thực hiện trong vòng lặp tool;
  không có bộ planner riêng.
- ConversationMemory, ProjectMemory, UserPreferences, KnowledgeIndex: các bảng và `kind` trong `memory/store.py`.
  Tìm kiếm theo từ khóa, chưa dùng embedding. Chưa tự tóm tắt context; lượt cũ nhất bị bỏ khi tràn.

`verified=true` chỉ khi có lệnh test (không tính `compile`) trả exit code 0 sau lần ghi cuối.
Nó chứng minh bộ test đã qua, không chứng minh bộ test đủ tốt.
