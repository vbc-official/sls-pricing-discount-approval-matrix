#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="186"
SKILL_SLUG="sls-pricing-discount-approval-matrix"
REPO_URL="https://github.com/vbc-official/sls-pricing-discount-approval-matrix.git"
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
  printf '  - %s: %s\n' "Cơ cấu giá vốn & Biên lợi nhuận mục tiêu" "Giá vốn hàng bán (COGS), chi phí triển khai trực tiếp, biên lợi nhuận gộp chuẩn và biên tối thiểu cho phép."
  printf '  - %s: %s\n' "Cơ cấu cấp bậc nhân sự" "Các cấp phê duyệt: Sales Executive, Sales Manager/Team Lead, Sales Director, CFO/CEO."
  printf '  - %s: %s\n' "Các yếu tố đổi lấy chiết khấu (Value Levers)" "Số lượng mua (Volume), thời hạn cam kết (12/24/36 tháng), tỷ lệ trả trước (Upfront Payment)."
  printf '  - %s: %s\n' "Lịch sử mức giảm giá thực tế" "Mức chiết khấu trung bình và biên độ giảm giá phổ biến trong các hợp đồng 6 tháng qua."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng Ma trận Chiết khấu và Thẩm quyền phê duyệt (Tier 1, 2, 3, Deal Desk)."
  printf '%s\n' "2. [ ] Bảng quy đổi điều kiện đối ứng (Give-Get) theo sản lượng, kỳ hạn và thanh toán."
  printf '%s\n' "3. [ ] Mẫu phiếu đề nghị duyệt giá nhanh (Deal Approval Request) tích hợp trên CRM."
  printf '%s\n' "4. [ ] Báo cáo theo dõi Tỷ lệ chiết khấu trung bình và Biên lợi nhuận gộp theo từng nhân viên."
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
