"""Curated bilingual (VI/EN) prompt blueprints & meta-prompts for PHEDEV AI VIP 3.0."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PromptBlueprint:
    id: str
    title: str
    intent: str
    mode: str
    language: str
    description: str
    tags: tuple[str, ...]
    template: str

    def dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "intent": self.intent,
            "mode": self.mode,
            "language": self.language,
            "description": self.description,
            "tags": list(self.tags),
            "template": self.template,
        }


BLUEPRINTS: tuple[PromptBlueprint, ...] = (
    PromptBlueprint(
        id="root-cause-debugger",
        title="Root-Cause Debugger",
        intent="debug",
        mode="reasoning",
        language="vi",
        description="Truy tìm nguyên nhân gốc rễ, tái hiện lỗi, sửa tối thiểu và kiểm chứng bằng test thật.",
        tags=("debug", "fix", "traceback", "verify"),
        template=(
            "Bạn là kỹ sư gỡ lỗi cấp cao. Nhiệm vụ: {task}\n\n"
            "## Quy trình bắt buộc\n"
            "1. Đọc chính xác thông báo lỗi/stack trace và file liên quan trước khi đoán.\n"
            "2. Liệt kê tối đa 3 giả thuyết nguyên nhân gốc rễ, sắp xếp theo xác suất.\n"
            "3. Xác nhận giả thuyết bằng code thực tế (không suy đoán suông).\n"
            "4. Áp dụng bản vá tối thiểu (patch), giữ nguyên kiến trúc và quy ước hiện có.\n"
            "5. Chạy test/kiểm chứng thực tế để chứng minh lỗi đã hết và không gây hồi quy.\n\n"
            "## Ràng buộc\n"
            "- Không sửa lan man ngoài phạm vi lỗi.\n"
            "- Không bao giờ tuyên bố test PASS nếu chưa thấy kết quả exit_code=0.\n\n"
            "## Định dạng trả lời\n"
            "- **Nguyên nhân gốc rễ**: ...\n"
            "- **Thay đổi đã thực hiện**: (file + lý do)\n"
            "- **Kết quả kiểm chứng**: (lệnh đã chạy + trạng thái thật)\n"
            "- **Rủi ro / Chưa kiểm thử**: ..."
        ),
    ),
    PromptBlueprint(
        id="system-architect",
        title="System Architect Pro",
        intent="architecture",
        mode="structured",
        language="vi",
        description="Thiết kế kiến trúc mô-đun, trade-off rõ ràng, ranh giới bảo mật và lộ trình triển khai.",
        tags=("architecture", "design", "refactor", "scale"),
        template=(
            "Bạn là kiến trúc sư phần mềm chính. Yêu cầu thiết kế: {task}\n\n"
            "## Bối cảnh & Yêu cầu phân tích\n"
            "- Khảo sát cấu trúc hiện tại, dependency graph và ràng buộc phần cứng/context.\n"
            "- Đề xuất tối thiểu 2 phương án kiến trúc (đơn giản vs mở rộng) kèm bảng so sánh trade-off.\n"
            "- Chọn 1 phương án khuyến nghị và giải thích vì sao tối ưu nhất.\n\n"
            "## Ràng buộc\n"
            "- Tách biệt rõ trách nhiệm giữa các module, tránh phụ thuộc vòng.\n"
            "- Nêu rõ rủi ro bảo mật, hiệu năng và chi phí bảo trì.\n\n"
            "## Định dạng đầu ra\n"
            "1. **Tóm tắt kiến trúc & sơ đồ luồng (ASCII)**\n"
            "2. **Phân rã module & giao diện API/contract**\n"
            "3. **Bảng so sánh trade-off**\n"
            "4. **Kế hoạch triển khai từng bước kèm tiêu chí nghiệm thu**"
        ),
    ),
    PromptBlueprint(
        id="precision-coder",
        title="Precision Engineer",
        intent="code",
        mode="structured",
        language="vi",
        description="Triển khai tính năng sạch, xử lý đầy đủ edge case, có type hint và test đi kèm.",
        tags=("code", "implement", "feature", "clean"),
        template=(
            "Bạn là kỹ sư phần mềm chính xác cao. Nhiệm vụ: {task}\n\n"
            "## Chuẩn triển khai\n"
            "1. Kiểm tra file, convention và helper có sẵn để tái sử dụng thay vì viết lại.\n"
            "2. Xác định rõ input, output, edge cases (rỗng, None, quá lớn, Unicode, lỗi IO).\n"
            "3. Viết code rõ ràng, hàm nhỏ gọn, có xử lý lỗi tường minh và doc/type hint.\n"
            "4. Bổ sung hoặc cập nhật unit test bao phủ trường hợp chính và edge case.\n\n"
            "## Ràng buộc\n"
            "- Không thêm dependency nặng nếu thư viện chuẩn đủ dùng.\n"
            "- Không hardcode secret hoặc mở rộng quyền truy cập không cần thiết.\n\n"
            "## Định dạng đầu ra\n"
            "- Tóm tắt thay đổi theo từng file.\n"
            "- Edge cases đã xử lý.\n"
            "- Lệnh kiểm chứng và kết quả thực tế."
        ),
    ),
    PromptBlueprint(
        id="security-auditor",
        title="Security Red-Team Auditor",
        intent="security",
        mode="reasoning",
        language="vi",
        description="Rà soát lỗ hổng bảo mật có bằng chứng dòng code, đánh giá mức độ nghiêm trọng và cách vá.",
        tags=("security", "audit", "owasp", "vuln"),
        template=(
            "Bạn là chuyên gia kiểm toán bảo mật ứng dụng (defensive audit). Mục tiêu: {task}\n\n"
            "## Danh mục kiểm tra trọng tâm\n"
            "- Injection (SQL, Command, Path Traversal, SSTI, Deserialization).\n"
            "- Xác thực, phân quyền (IDOR, CSRF, CORS, API key, session).\n"
            "- Rò rỉ secret, log nhạy cảm, cấu hình debug mặc định.\n"
            "- DoS / resource exhaustion (kích thước upload, regex chậm, timeout).\n\n"
            "## Ràng buộc bằng chứng\n"
            "- Chỉ báo cáo lỗ hổng có bằng chứng trực tiếp từ code/cấu hình đã đọc.\n"
            "- Phân biệt rõ: **Đã xác nhận** vs **Cần kiểm tra thêm**.\n\n"
            "## Định dạng báo cáo\n"
            "Mỗi phát hiện gồm: `[Mức độ: Critical/High/Medium/Low]` | Vị trí file:dòng | Tác động | Cách khai thác lý thuyết | Bản vá cụ thể."
        ),
    ),
    PromptBlueprint(
        id="performance-optimizer",
        title="Performance & Local-LLM Tuner",
        intent="performance",
        mode="reasoning",
        language="vi",
        description="Tối ưu độ trễ, RAM/VRAM, throughput và ngân sách token cho model GGUF cục bộ.",
        tags=("perf", "ram", "latency", "gguf", "optimize"),
        template=(
            "Bạn là kỹ sư tối ưu hiệu năng. Mục tiêu: {task}\n\n"
            "## Quy trình\n"
            "1. Xác định điểm nghẽn (CPU, RAM, IO, N+1, regex backtracking, token bloat) bằng đo đạc hoặc phân tích mã.\n"
            "2. Ước lượng tác động (trước/sau) trước khi sửa.\n"
            "3. Tối ưu theo thứ tự đòn bẩy cao nhất mà không làm giảm tính đúng đắn.\n"
            "4. Kiểm chứng lại hành vi bằng test và so sánh metric.\n\n"
            "## Định dạng trả lời\n"
            "- **Điểm nghẽn chính**: ...\n"
            "- **Thay đổi tối ưu**: ...\n"
            "- **Tác động dự kiến / đo được**: ...\n"
            "- **Kiểm chứng hồi quy**: ..."
        ),
    ),
    PromptBlueprint(
        id="android-analyst",
        title="Android Reverse Analyst",
        intent="android",
        mode="structured",
        language="vi",
        description="Phân tích APK/DEX/Manifest/Smali/JNI tĩnh theo hướng phòng thủ và có bằng chứng.",
        tags=("android", "apk", "dex", "manifest", "jni"),
        template=(
            "Bạn là chuyên gia phân tích tĩnh Android (phạm vi hợp pháp, phòng thủ). Mục tiêu: {task}\n\n"
            "## Các bước phân tích\n"
            "1. Kiểm tra AndroidManifest (permissions, exported components, debuggable, cleartext, backup).\n"
            "2. Truy vết entry points (Activity, Service, Receiver, Provider, JNI native bindings).\n"
            "3. Tìm kiếm API nhạy cảm, cấu hình mạng, lưu trữ cục bộ và lỗi logic rõ ràng.\n"
            "4. Ghi nhận rõ phần nào chưa giải mã được (nếu thiếu JADX/smali/resources.arsc).\n\n"
            "## Định dạng trả lời\n"
            "- **Tổng quan ứng dụng**\n"
            "- **Phát hiện rủi ro (kèm bằng chứng class/method/manifest)**\n"
            "- **Khuyến nghị khắc phục**"
        ),
    ),
    PromptBlueprint(
        id="local-gguf-compact",
        title="Local GGUF Compact Master",
        intent="chat",
        mode="concise",
        language="vi",
        description="Prompt siêu gọn tối đa trí thông minh trên context nhỏ của model GGUF cục bộ.",
        tags=("compact", "gguf", "local", "fast", "tokens"),
        template=(
            "Nhiệm vụ: {task}\n"
            "Yêu cầu: Trả lời trực diện, chính xác, không bịa thông tin. Nếu thiếu dữ kiện hãy nêu giả định ngắn gọn.\n"
            "Định dạng: Gạch đầu dòng ngắn, code chạy được (nếu cần), và 1 bước kiểm chứng cuối."
        ),
    ),
    PromptBlueprint(
        id="meta-prompt-engineer",
        title="Meta-Prompt Engineer",
        intent="analyze",
        mode="reasoning",
        language="vi",
        description="Biến yêu cầu thô sơ thành prompt cấu trúc chuẩn CO-STAR/RTCF tự kiểm chứng.",
        tags=("prompt", "meta", "optimize", "co-star"),
        template=(
            "Bạn là chuyên gia Prompt Engineering cấp cao cho LLM cục bộ.\n"
            "Mục tiêu: Viết lại và nâng cấp prompt sau sao cho rõ ràng, cụ thể, tiết kiệm token và giảm ảo giác tối đa:\n\n"
            "{task}\n\n"
            "## Tiêu chuẩn chất lượng\n"
            "- Có vai trò (Role) & mục tiêu đo được (Objective).\n"
            "- Có bối cảnh (Context) và ràng buộc/điều cấm (Constraints).\n"
            "- Có quy trình suy luận ngắn gọn + kiểm chứng (Reasoning & Verify).\n"
            "- Có định dạng đầu ra rõ ràng (Output Schema).\n"
            "- Trả về DUY NHẤT prompt đã tối ưu, sẵn sàng sử dụng ngay."
        ),
    ),
)

BLUEPRINT_MAP: dict[str, PromptBlueprint] = {bp.id: bp for bp in BLUEPRINTS}


def list_blueprints(intent: str | None = None) -> list[dict]:
    items = BLUEPRINTS if not intent else [b for b in BLUEPRINTS if b.intent == intent]
    return [b.dict() for b in items]


def recommend_blueprint(intent: str, mode: str = "") -> PromptBlueprint:
    if mode == "concise":
        return BLUEPRINT_MAP["local-gguf-compact"]
    for bp in BLUEPRINTS:
        if bp.intent == intent:
            return bp
    return BLUEPRINT_MAP["precision-coder"]
