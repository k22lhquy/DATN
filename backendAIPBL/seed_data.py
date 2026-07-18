import requests
import json
import base64

BASE_URL = "http://localhost:8000"

# ──────────────────────────────────────────────
# TÀI KHOẢN DUY NHẤT
# ──────────────────────────────────────────────
USER = {
    "username": "lehuuquy",
    "password": "123456789"
}

# ──────────────────────────────────────────────
# 20 BÀI Q&A NHIỀU CHỦ ĐỀ
# ──────────────────────────────────────────────
QA_DATA = [
{
    "body": "Đại học Bách khoa Đà Nẵng được thành lập vào năm nào?",
    "tags": ["bach_khoa", "gioi_thieu"],
    "answers": [
        "Đại học Bách khoa Đà Nẵng được thành lập vào năm 1975.",
        "Đây là một trong những trường kỹ thuật hàng đầu khu vực miền Trung.",
        "Trường trực thuộc Đại học Đà Nẵng.",
        "Trường có lịch sử phát triển lâu đời.",
        "Nhiều thế hệ kỹ sư đã được đào tạo tại đây."
    ]
},
{
    "body": "Đại học Bách khoa Đà Nẵng trực thuộc đơn vị nào?",
    "tags": ["bach_khoa", "gioi_thieu"],
    "answers": [
        "Trường trực thuộc Đại học Đà Nẵng.",
        "Đây là trường thành viên của Đại học Đà Nẵng.",
        "Trường đào tạo đa ngành về kỹ thuật và công nghệ.",
        "Có quy mô đào tạo lớn tại miền Trung.",
        "Trường hợp tác với nhiều doanh nghiệp và trường quốc tế."
    ]
},
{
    "body": "Đại học Bách khoa Đà Nẵng đào tạo những nhóm ngành nào?",
    "tags": ["dao_tao", "nganh_hoc"],
    "answers": [
        "Trường đào tạo nhiều ngành kỹ thuật và công nghệ.",
        "Có các ngành công nghệ thông tin, điện, cơ khí, xây dựng.",
        "Ngoài ra còn có hóa học, môi trường và kiến trúc.",
        "Chương trình đào tạo được cập nhật theo nhu cầu doanh nghiệp.",
        "Sinh viên có nhiều lựa chọn ngành học."
    ]
},
{
    "body": "Ngành Công nghệ thông tin tại Đại học Bách khoa Đà Nẵng có gì nổi bật?",
    "tags": ["cntt", "dao_tao"],
    "answers": [
        "Ngành Công nghệ thông tin là một trong những ngành thu hút nhiều sinh viên.",
        "Sinh viên được học từ cơ bản đến chuyên sâu.",
        "Có nhiều môn về AI, dữ liệu và phát triển phần mềm.",
        "Sinh viên được thực hành thông qua các dự án.",
        "Có nhiều cơ hội thực tập tại doanh nghiệp."
    ]
},
{
    "body": "Đại học Bách khoa Đà Nẵng có những phương thức tuyển sinh nào?",
    "tags": ["tuyen_sinh"],
    "answers": [
        "Trường áp dụng nhiều phương thức tuyển sinh.",
        "Có xét điểm thi tốt nghiệp THPT.",
        "Có xét tuyển theo quy định của Đại học Đà Nẵng.",
        "Một số ngành có tiêu chí xét tuyển riêng.",
        "Thông tin tuyển sinh được công bố hằng năm."
    ]
},
{
    "body": "Sinh viên Đại học Bách khoa Đà Nẵng có cơ hội thực tập không?",
    "tags": ["thuc_tap"],
    "answers": [
        "Sinh viên có nhiều cơ hội thực tập tại doanh nghiệp.",
        "Trường hợp tác với nhiều công ty trong và ngoài nước.",
        "Thực tập giúp sinh viên tích lũy kinh nghiệm thực tế.",
        "Nhiều sinh viên được tuyển dụng ngay sau kỳ thực tập.",
        "Đây là lợi thế lớn của các ngành kỹ thuật."
    ]
},
{
    "body": "Thư viện Đại học Bách khoa Đà Nẵng có gì?",
    "tags": ["thu_vien"],
    "answers": [
        "Thư viện có nhiều tài liệu chuyên ngành.",
        "Sinh viên có thể học nhóm và tự học.",
        "Có nhiều sách tiếng Việt và tiếng Anh.",
        "Thư viện hỗ trợ tra cứu tài liệu điện tử.",
        "Không gian học tập được đầu tư hiện đại."
    ]
},
{
    "body": "Đại học Bách khoa Đà Nẵng có ký túc xá không?",
    "tags": ["ky_tuc_xa"],
    "answers": [
        "Sinh viên có thể đăng ký ở ký túc xá.",
        "Ký túc xá phục vụ nhiều sinh viên ngoại tỉnh.",
        "Chi phí ở ký túc xá tương đối hợp lý.",
        "Có nhiều tiện ích phục vụ sinh hoạt.",
        "Việc đăng ký tuân theo quy định của nhà trường."
    ]
},
{
    "body": "Hoạt động nghiên cứu khoa học tại Đại học Bách khoa Đà Nẵng như thế nào?",
    "tags": ["nghien_cuu"],
    "answers": [
        "Sinh viên được khuyến khích tham gia nghiên cứu khoa học.",
        "Có nhiều đề tài cấp trường và cấp bộ.",
        "Nghiên cứu giúp nâng cao kỹ năng chuyên môn.",
        "Nhiều nhóm nghiên cứu đạt giải thưởng.",
        "Giảng viên luôn hỗ trợ sinh viên thực hiện đề tài."
    ]
},
{
    "body": "Sinh viên Đại học Bách khoa Đà Nẵng có nhiều câu lạc bộ không?",
    "tags": ["clb", "sinh_vien"],
    "answers": [
        "Trường có nhiều câu lạc bộ học thuật.",
        "Có các câu lạc bộ kỹ năng và thể thao.",
        "Sinh viên dễ dàng tham gia hoạt động ngoại khóa.",
        "Các câu lạc bộ giúp phát triển kỹ năng mềm.",
        "Nhiều sự kiện được tổ chức hằng năm."
    ]
},
{
    "body": "Đại học Bách khoa Đà Nẵng có hợp tác quốc tế không?",
    "tags": ["hop_tac"],
    "answers": [
        "Trường có nhiều chương trình hợp tác quốc tế.",
        "Có trao đổi sinh viên với các trường nước ngoài.",
        "Một số chương trình đào tạo có yếu tố quốc tế.",
        "Giảng viên thường xuyên tham gia nghiên cứu quốc tế.",
        "Sinh viên có thêm nhiều cơ hội học tập."
    ]
},
{
    "body": "Cơ sở vật chất của Đại học Bách khoa Đà Nẵng như thế nào?",
    "tags": ["co_so_vat_chat"],
    "answers": [
        "Trường có nhiều phòng học hiện đại.",
        "Các phòng thí nghiệm được đầu tư.",
        "Có hệ thống phòng máy phục vụ học tập.",
        "Trang thiết bị được nâng cấp thường xuyên.",
        "Sinh viên có môi trường học tập thuận lợi."
    ]
},
{
    "body": "Sinh viên năm nhất cần chuẩn bị gì khi học tại Đại học Bách khoa Đà Nẵng?",
    "tags": ["tan_sinh_vien"],
    "answers": [
        "Nên tìm hiểu chương trình đào tạo.",
        "Làm quen với hệ thống đăng ký học phần.",
        "Chuẩn bị kỹ năng tự học.",
        "Tham gia các hoạt động đầu khóa.",
        "Xây dựng kế hoạch học tập từ sớm."
    ]
},
{
    "body": "Đại học Bách khoa Đà Nẵng có đào tạo sau đại học không?",
    "tags": ["sau_dai_hoc"],
    "answers": [
        "Trường đào tạo thạc sĩ và tiến sĩ.",
        "Có nhiều ngành đào tạo sau đại học.",
        "Chương trình hướng đến nghiên cứu và ứng dụng.",
        "Nhiều giảng viên có trình độ cao.",
        "Đây là địa chỉ đào tạo uy tín."
    ]
},
{
    "body": "Sinh viên Đại học Bách khoa Đà Nẵng có cơ hội việc làm như thế nào?",
    "tags": ["viec_lam"],
    "answers": [
        "Sinh viên có nhiều cơ hội việc làm sau tốt nghiệp.",
        "Nhiều doanh nghiệp tuyển dụng trực tiếp tại trường.",
        "Kỹ sư của trường được đánh giá cao.",
        "Nhu cầu nhân lực kỹ thuật luôn lớn.",
        "Tỷ lệ có việc làm sau tốt nghiệp khá cao."
    ]
},
{
    "body": "Đại học Bách khoa Đà Nẵng có tổ chức cuộc thi học thuật không?",
    "tags": ["hoc_thuat"],
    "answers": [
        "Trường thường xuyên tổ chức các cuộc thi học thuật.",
        "Có nhiều cuộc thi về lập trình và robot.",
        "Sinh viên được khuyến khích sáng tạo.",
        "Các cuộc thi giúp nâng cao kỹ năng.",
        "Đây là môi trường tốt để học hỏi."
    ]
},
{
    "body": "Vai trò của giảng viên tại Đại học Bách khoa Đà Nẵng là gì?",
    "tags": ["giang_vien"],
    "answers": [
        "Giảng viên hướng dẫn học tập và nghiên cứu.",
        "Nhiều giảng viên có học vị tiến sĩ.",
        "Giảng viên tích cực hỗ trợ sinh viên.",
        "Có nhiều kinh nghiệm thực tiễn.",
        "Thường xuyên cập nhật kiến thức mới."
    ]
},
{
    "body": "Sinh viên có nên tham gia nghiên cứu khoa học từ năm nhất không?",
    "tags": ["nghien_cuu"],
    "answers": [
        "Sinh viên có thể tham gia từ năm nhất.",
        "Nghiên cứu giúp rèn luyện tư duy.",
        "Có thể học hỏi từ các anh chị khóa trên.",
        "Giảng viên luôn hỗ trợ các nhóm nghiên cứu.",
        "Đây là cơ hội phát triển bản thân."
    ]
},
{
    "body": "Đại học Bách khoa Đà Nẵng có những hoạt động dành cho tân sinh viên?",
    "tags": ["tan_sinh_vien"],
    "answers": [
        "Có tuần sinh hoạt công dân đầu khóa.",
        "Tân sinh viên được hướng dẫn đăng ký học phần.",
        "Có nhiều hoạt động giao lưu.",
        "Sinh viên được giới thiệu về các câu lạc bộ.",
        "Đây là dịp làm quen với môi trường đại học."
    ]
},
{
    "body": "Môi trường học tập tại Đại học Bách khoa Đà Nẵng như thế nào?",
    "tags": ["moi_truong"],
    "answers": [
        "Môi trường học tập năng động.",
        "Sinh viên được khuyến khích sáng tạo.",
        "Có nhiều hoạt động học thuật và ngoại khóa.",
        "Tinh thần tự học được đề cao.",
        "Đây là môi trường phù hợp cho sinh viên kỹ thuật."
    ]
}
]
# ──────────────────────────────────────────────
# HÀM TIỆN ÍCH
# ──────────────────────────────────────────────
def register_user(user):
    return requests.post(f"{BASE_URL}/auth/register", json=user).json()

def login_user(user):
    r = requests.post(f"{BASE_URL}/auth/login", json=user).json()
    if r.get("success"):
        return r["data"]["access_token"]
    return None

def auth_headers(token):
    return {"Authorization": f"Bearer {token}"}

def create_question(token, body, tags):
    return requests.post(
        f"{BASE_URL}/qa/questions",
        json={"body": body, "tags": tags},
        headers=auth_headers(token)
    ).json()

def create_answer(token, question_id, body):
    return requests.post(
        f"{BASE_URL}/qa/questions/{question_id}/answers",
        data={"body": body},
        headers=auth_headers(token)
    ).json()

# ──────────────────────────────────────────────
# MAIN
# ──────────────────────────────────────────────
def main():
    print("🌱 SEED DATA - 1 ACCOUNT + 20 Q&A")

    # Đăng ký (nếu đã tồn tại thì bỏ qua)
    reg = register_user(USER)
    if not reg.get("success"):
        print("⚠️ Tài khoản có thể đã tồn tại, tiếp tục đăng nhập...")

    token = login_user(USER)
    if not token:
        print("❌ Đăng nhập thất bại!")
        return

    print(f"✅ Đăng nhập thành công: {USER['username']}")

    # Tạo 20 câu hỏi và tự trả lời
    for i, qa in enumerate(QA_DATA, 1):

        q = create_question(
            token,
            qa["body"],
            qa["tags"]
        )

        qid = q.get("data", {}).get("id")

        if not qid:
            print(f"❌ Lỗi tạo câu hỏi {i}")
            continue

        for answer in qa["answers"]:
            create_answer(token, qid, answer)

        print(
            f"✅ [{i}/{len(QA_DATA)}] "
            f"{qa['body']} "
            f"({len(qa['answers'])} answers)"
        )

    print("\n🎉 Hoàn tất seed dữ liệu!")

if __name__ == "__main__":
    main()
