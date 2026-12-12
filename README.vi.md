# Hikaru Research

[English](README.md) · Tiếng Việt

Bộ skill nghiên cứu đa nguồn với một điểm vào `hikaru-research`, năm mô-đun đọc theo nhu cầu và ba mẫu để truy lại từng kết luận. Hướng dẫn cho agent được viết bằng tiếng Anh; báo cáo theo ngôn ngữ bạn chỉ định hoặc theo ngôn ngữ câu hỏi. Có thể tìm nguồn bằng nhiều ngôn ngữ. Không cần API riêng hay skill bổ sung, nhưng cần công cụ truy cập nguồn nếu muốn nghiên cứu trực tuyến.

## Sử dụng

Sao chép nguyên thư mục [skills/hikaru-research](skills/hikaru-research) vào thư mục skill của agent rồi làm mới danh mục. Nếu agent hỗ trợ Skills CLI:

```sh
npx skills add Hikaru259/hikaru-research --skill hikaru-research
```

Trong giao diện có hỗ trợ lệnh slash, thử các yêu cầu sau. Nếu không, gọi tên skill trong lời nhắn. Các cờ chỉ mô tả độ sâu cho agent, không phải tùy chọn của một phần mềm dòng lệnh.

```text
/hikaru-research --quick Đối chiếu hai báo cáo doanh thu này, có dùng chung mẫu số không?
/hikaru-research --deep So sánh phản hồi của người học với thí nghiệm về ghi nhớ khi dùng flashcard. Tìm nguồn Việt và Anh.
/hikaru-research --rigorous Đánh giá hiệu quả của tuần làm việc 4 ngày. Tách số giờ, năng suất, tỷ lệ nghỉ việc. Xuất báo cáo và hai bảng CSV.
```

| Mức | Khi dùng | Đầu ra |
|---|---|---|
| quick | Quyết định hẹp | Kết luận, nguồn, giới hạn |
| deep (mặc định) | Đối chiếu nhiều góc nhìn | Bảng nhận định, nguồn, mâu thuẫn |
| rigorous | Kết luận cần kiểm tra lại | Thêm tiêu chí chọn, nhật ký tìm kiếm, kiểm tra ngược và trạng thái đánh giá độc lập |

## Cách đọc kết quả

Ví dụ giả định: một khảo sát được ba báo đăng lại vẫn chỉ có một nhóm dữ liệu. Mã S chỉ tài liệu, G chỉ nhóm dữ liệu, C chỉ nhận định. Các mã trong mỗi ô CSV phân tách bằng `;`. Không tự nhận đã đọc bản gốc nếu chỉ được cấp đoạn trích. Xem [hướng dẫn](skills/hikaru-research/SKILL.md) và [mẫu báo cáo](skills/hikaru-research/assets/report.md).

Quy trình không thay thế chuyên gia, không tự chạy lại thí nghiệm và không bảo đảm đã tìm hết tài liệu. Không gửi tài liệu riêng tư cho dịch vụ ngoài. Để kiểm tra cấu trúc gói, chạy `python tests/check.py` với Python 3.9+; không cần mạng. Kiểm thử hành vi thủ công: [tình huống](tests/scenarios.md).

## Nguồn cảm hứng

Hướng dẫn được viết riêng cho dự án, không đóng gói mã hay skill của bên thứ ba. Tham khảo phương pháp của [K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills) (literature-review, scientific-critical-thinking, market-research-reports), [Tavily](https://github.com/tavily-ai/skills) (chia câu hỏi và tìm nguồn), [Anthropic](https://github.com/anthropics/knowledge-work-plugins) (tổng hợp và khử trùng), [Last30Days](https://github.com/mvanhorn/last30days-skill) (cộng đồng) và [ECC](https://github.com/affaan-m/ECC) (phản chứng và quyết định).
