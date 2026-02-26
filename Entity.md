# Danh Sách Các Thực Thể (Entities) - Hệ Thống "Giúp nhau quanh đây"

## 1. User (Người Dùng)
**Mô tả:** Lưu trữ thông tin cơ bản của các người dùng hệ thống
**Thuộc tính:**
- `user_id` (PK): Định danh duy nhất
- `email`: Email đăng ký
- `phone`: Số điện thoại
- `password`: Mật khẩu (đã hash)
- `full_name`: Họ và tên
- `avatar`: URL hình đại diện
- `latitude`: Tọa độ vị trí (kinh độ)
- `longitude`: Tọa độ vị trí (vĩ độ)
- `role`: Vai trò (REQUESTER, HELPER, ADMIN)
- `overall_rating`: Đánh giá trung bình
- `is_verified`: Trạng thái xác thực danh tính
- `is_active`: Trạng thái tài khoản
- `created_at`: Thời gian tạo
- `updated_at`: Thời gian cập nhật cuối

---

## 2. UserProfile (Hồ Sơ Cá Nhân)
**Mô tả:** Lưu trữ thông tin chi tiết hồ sơ người dùng
**Thuộc tính:**
- `profile_id` (PK): Định danh duy nhất
- `user_id` (FK): Liên kết tới User
- `bio`: Tiểu sử/Giới thiệu bản thân
- `skills`: Danh sách kỹ năng (JSON array)
- `address`: Địa chỉ chi tiết
- `identification_type`: Loại CMND/Thẻ (NATIONAL_ID, STUDENT_ID, PASSPORT)
- `identification_number`: Số CMND/Thẻ
- `identification_image`: URL hình ảnh chứng minh thư
- `verification_status`: Trạng thái xác thực (PENDING, APPROVED, REJECTED)
- `verification_date`: Ngày xác thực
- `updated_at`: Thời gian cập nhật

---

## 3. Category (Danh Mục Công Việc)
**Mô tả:** Lưu trữ các loại hình công việc hỗ trợ
**Thuộc tính:**
- `category_id` (PK): Định danh duy nhất
- `name`: Tên danh mục (VD: Sửa điện, Dọn nhà, Mua hộ)
- `description`: Mô tả chi tiết
- `icon`: URL icon/hình ảnh đại diện
- `is_active`: Trạng thái hoạt động
- `created_at`: Thời gian tạo
- `updated_at`: Thời gian cập nhật

---

## 4. JobRequest (Yêu Cầu Hỗ Trợ / Công Việc)
**Mô tả:** Lưu trữ các yêu cầu hỗ trợ từ người dùng
**Thuộc tính:**
- `request_id` (PK): Định danh duy nhất
- `requester_id` (FK): Người yêu cầu (liên kết tới User)
- `category_id` (FK): Danh mục công việc
- `title`: Tiêu đề yêu cầu
- `description`: Mô tả chi tiết
- `estimated_price`: Mức giá đề xuất
- `latitude`: Tọa độ vị trí (kinh độ)
- `longitude`: Tọa độ vị trí (vĩ độ)
- `address`: Địa chỉ chi tiết
- `status`: Trạng thái (POSTED, ACCEPTED, IN_PROGRESS, COMPLETED, CANCELLED)
- `priority`: Mức độ ưu tiên (LOW, MEDIUM, HIGH)
- `images`: Danh sách URL hình ảnh đính kèm (JSON array)
- `accepted_helper_id` (FK): ID của người hỗ trợ được chọn
- `created_at`: Thời gian tạo
- `updated_at`: Thời gian cập nhật
- `completed_at`: Thời gian hoàn thành

---

## 5. JobApplication (Ứng Tuyển / Nhận Việc)
**Mô tả:** Lưu trữ các đơn ứng tuyển từ người hỗ trợ
**Thuộc tính:**
- `application_id` (PK): Định danh duy nhất
- `job_request_id` (FK): Yêu cầu công việc
- `helper_id` (FK): Người hỗ trợ (liên kết tới User)
- `status`: Trạng thái ứng tuyển (PENDING, ACCEPTED, REJECTED, CANCELLED)
- `proposed_price`: Giá đề xuất
- `message`: Lời nhắn kèm theo
- `applied_at`: Thời gian ứng tuyển
- `responded_at`: Thời gian phản hồi

---

## 6. JobProgress (Tiến Độ Công Việc)
**Mô tả:** Theo dõi trạng thái tiến độ thực hiện công việc
**Thuộc tính:**
- `progress_id` (PK): Định danh duy nhất
- `job_request_id` (FK): Yêu cầu công việc
- `current_status`: Trạng thái hiện tại (STARTED, ON_THE_WAY, IN_PROGRESS, COMPLETED)
- `notes`: Ghi chú/Mô tả tiến độ
- `updated_at`: Thời gian cập nhật
- `updated_by`: ID người cập nhật

---

## 7. Evidence (Bằng Chứng Hoàn Thành)
**Mô tả:** Lưu trữ ảnh chứng minh công việc đã hoàn thành
**Thuộc tính:**
- `evidence_id` (PK): Định danh duy nhất
- `job_request_id` (FK): Yêu cầu công việc
- `helper_id` (FK): Người hỗ trợ
- `image_url`: URL hình ảnh bằng chứng
- `description`: Mô tả chi tiết
- `uploaded_at`: Thời gian tải lên

---

## 8. Message (Tin Nhắn)
**Mô tả:** Lưu trữ các tin nhắn giữa người dùng
**Thuộc tính:**
- `message_id` (PK): Định danh duy nhất
- `job_request_id` (FK): Yêu cầu công việc liên quan
- `sender_id` (FK): Người gửi (liên kết tới User)
- `receiver_id` (FK): Người nhận (liên kết tới User)
- `content`: Nội dung tin nhắn
- `is_read`: Trạng thái đã đọc
- `sent_at`: Thời gian gửi
- `read_at`: Thời gian đọc

---

## 9. Rating (Đánh Giá)
**Mô tả:** Lưu trữ đánh giá giữa người yêu cầu và người hỗ trợ
**Thuộc tính:**
- `rating_id` (PK): Định danh duy nhất
- `job_request_id` (FK): Yêu cầu công việc
- `rater_id` (FK): Người đánh giá (liên kết tới User)
- `ratee_id` (FK): Người bị đánh giá (liên kết tới User)
- `score`: Điểm đánh giá (1-5)
- `comment`: Nhận xét
- `created_at`: Thời gian tạo
- `updated_at`: Thời gian cập nhật

---

## 10. Report (Báo Cáo Vi Phạm)
**Mô tả:** Lưu trữ các báo cáo về hành vi vi phạm từ người dùng
**Thuộc tính:**
- `report_id` (PK): Định danh duy nhất
- `reporter_id` (FK): Người báo cáo (liên kết tới User)
- `reported_user_id` (FK): Người bị báo cáo (liên kết tới User)
- `job_request_id` (FK): Yêu cầu công việc liên quan (tùy chọn)
- `reason`: Lý do báo cáo (FRAUD, BAD_BEHAVIOR, INAPPROPRIATE_CONTENT, SPAM)
- `description`: Mô tả chi tiết
- `status`: Trạng thái (PENDING, RESOLVED, REJECTED)
- `admin_notes`: Ghi chú từ quản trị viên
- `created_at`: Thời gian tạo
- `resolved_at`: Thời gian giải quyết

---

## 11. Notification (Thông Báo)
**Mô tả:** Lưu trữ các thông báo cho người dùng
**Thuộc tính:**
- `notification_id` (PK): Định danh duy nhất
- `user_id` (FK): Người nhận thông báo (liên kết tới User)
- `type`: Loại thông báo (JOB_APPLICATION, JOB_ACCEPTED, JOB_COMPLETED, NEW_MESSAGE, RATING)
- `title`: Tiêu đề
- `content`: Nội dung
- `related_entity_id`: ID của thực thể liên quan (job_request_id, message_id, v.v.)
- `is_read`: Trạng thái đã đọc
- `created_at`: Thời gian tạo
- `read_at`: Thời gian đọc

---

## 12. Statistics (Thống Kê)
**Mô tả:** Lưu trữ dữ liệu thống kê hệ thống
**Thuộc tính:**
- `stat_id` (PK): Định danh duy nhất
- `stat_date`: Ngày thống kê
- `new_users_count`: Số người dùng mới
- `completed_jobs_count`: Số công việc hoàn thành
- `total_users_count`: Tổng số người dùng
- `total_jobs_count`: Tổng số công việc
- `average_rating`: Đánh giá trung bình
- `total_revenue`: Tổng doanh thu (nếu có tính năng thanh toán)

---

## Mối Quan Hệ Giữa Các Entities

### Sơ Đồ Quan Hệ (ER Diagram):

```
User
├── 1 → ∞ UserProfile
├── 1 → ∞ JobRequest (as requester)
├── 1 → ∞ JobApplication (as helper)
├── 1 → ∞ JobProgress (as updater)
├── 1 → ∞ Evidence (as helper)
├── 1 → ∞ Message (as sender)
├── 1 → ∞ Message (as receiver)
├── 1 → ∞ Rating (as rater)
├── 1 → ∞ Rating (as ratee)
├── 1 → ∞ Report (as reporter)
├── 1 → ∞ Report (as reported_user)
└── 1 → ∞ Notification

Category
└── 1 → ∞ JobRequest

JobRequest
├── 1 → ∞ JobApplication
├── 1 → ∞ Message
├── 1 → ∞ JobProgress
├── 1 → ∞ Evidence
├── 1 → ∞ Rating
└── 1 → ∞ Report
```

---

## Ghi Chú:
- **PK**: Primary Key (Khóa chính)
- **FK**: Foreign Key (Khóa ngoại)
- Tất cả các timestamps được lưu dưới dạng ISO 8601
- Các JSON array được sử dụng cho các trường có thể chứa nhiều giá trị (skills, images)
- Role của User có 3 loại: REQUESTER (Người yêu cầu), HELPER (Người hỗ trợ), ADMIN (Quản trị viên)
