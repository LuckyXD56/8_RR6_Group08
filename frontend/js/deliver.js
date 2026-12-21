/**
 * US03 – Chuyển trạng thái hợp đồng On-going -> Delivered.
 * Sử dụng các tiện ích chung trong common.js.
 * **Người tổng hợp:** Bounsavath Ameena
 */
(function () {
  const area = document.getElementById("deliver-area");
  if (!area) return;

  const common = window.RR6Common;

  if (!common) {
    area.textContent = "Không tải được tiện ích hệ thống (common.js).";
    return;
  }

  const params = new URLSearchParams(window.location.search);
  const contractId =
    params.get("id") ||
    params.get("contractId") ||
    params.get("contract_id");

  if (!contractId) {
    area.innerHTML = `
      <h3>US03 – Bàn giao hợp đồng</h3>
      <p class="muted">
        Không tìm thấy mã hợp đồng trong đường dẫn.
      </p>
    `;
    return;
  }

  function render(contractStatus) {
    if (contractStatus && contractStatus !== "On-going") {
      area.innerHTML = "";
      return;
    }

    const user = common.getCurrentUser();

    area.innerHTML = `
      <h3>US03 – Chuyển trạng thái hợp đồng</h3>
      <p>Mã hợp đồng: <strong>${escapeHtml(contractId)}</strong></p>
      <p id="deliver-message" class="muted">
        Chỉ Admin hoặc Staff mới được chuyển trạng thái hợp đồng.
      </p>
      <button type="button" id="btn-deliver" class="btn btn-primary">
        Xác nhận đã bàn giao (Delivered)
      </button>
    `;

    const button = document.getElementById("btn-deliver");
    const message = document.getElementById("deliver-message");

    const allowed = user && ["Admin", "Staff"].includes(user.Role);

    if (!allowed) {
      button.disabled = true;
      message.textContent = user
        ? "Tài khoản hiện tại không có quyền thực hiện chức năng này."
        : "Vui lòng chọn tài khoản Admin hoặc Staff để thực hiện.";
      return;
    }

    button.addEventListener("click", async () => {
      const confirmed = window.confirm(
        `Bạn có chắc muốn chuyển hợp đồng ${contractId} sang Delivered không?`
      );

      if (!confirmed) return;

      button.disabled = true;
      message.textContent = "Đang xử lý...";

      try {
        const result = await common.apiFetch(
          `/api/contracts/${encodeURIComponent(contractId)}/deliver`,
          { method: "POST" }
        );

        message.textContent =
          result.Message || "Đã chuyển trạng thái sang Delivered.";

        message.className = "success";

      } catch (error) {
        message.textContent = error.message;
        message.className = "error";

      } finally {
        button.disabled = false;
      }
    });
  }

  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, (char) => ({
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
      "'": "&#39;"
    })[char]);
  }

  document.addEventListener("rr6:contractLoaded", (e) => {
    const detail = e.detail || {};
    const contract = detail.contract || detail;
    render(contract ? contract.Status || contract.status : null);
  });

  render();
})();
