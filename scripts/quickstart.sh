#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="483"
SKILL_SLUG="ceo-enterprise-risk-register"
REPO_URL="https://github.com/vbc-official/ceo-enterprise-risk-register.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Kế hoạch kinh doanh & Quy trình lõi" "Các mục tiêu chiến lược năm, chuỗi cung ứng, hệ thống IT và các hợp đồng trọng yếu."
  printf '  - %s: %s\n' "Lịch sử sự cố 24 tháng qua" "Các sự cố đã từng xảy ra (truy thu thuế, mất điện/hệ thống, khiếu nại khách hàng, nghỉ việc hàng loạt...)."
  printf '  - %s: %s\n' "Danh sách đối tác & Khách hàng tập trung" "Tỷ trọng doanh thu từ top 5 khách hàng và tỷ trọng phụ thuộc vào top 5 nhà cung cấp."
  printf '  - %s: %s\n' "Khẩu vị rủi ro (Risk Appetite) của HĐQT" "Mức độ tổn thất tài chính hoặc uy tín tối đa mà doanh nghiệp chấp nhận được."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Sổ đăng ký rủi ro doanh nghiệp (Enterprise Risk Register) đầy đủ 5 nhóm trụ cột."
  printf '%s\n' "2. [ ] Bản đồ nhiệt rủi ro (Risk Heatmap 5x5) thể hiện Top 10 rủi ro ưu tiên."
  printf '%s\n' "3. [ ] Bảng Chỉ báo cảnh báo sớm (KRI) kèm ngưỡng kích hoạt hành động."
  printf '%s\n' "4. [ ] Phương án dự phòng và duy trì hoạt động liên tục (BCP) cho Top 5 rủi ro nghiêm trọng."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
