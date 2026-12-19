// Stub US01: Danh sách hợp đồng – Phụ trách: Lê Thị Mỹ Châu
/**
 * US01: Danh sách hợp đồng & lọc theo trạng thái (On-going / Delivered / Completed / Tất cả)
 * Phụ trách: Lê Thị Mỹ Châu (MSSV: 3120224016)
 */
(function () {
  const STATUS_OPTIONS = [
    { value: "", label: "Tất cả" },
    { value: "On-going", label: "On-going" },
    { value: "Delivered", label: "Delivered" },
    { value: "Completed", label: "Completed" },
  ];

  let currentFilter = "";

  async function loadContracts(status = "") {
    const area = document.getElementById("contracts-list-area");
    if (!area) return;

    const statusBar = area.querySelector("#us01-msg");
    const tbody = area.querySelector("#us01-tbody");
    if (statusBar) statusBar.textContent = "Đang tải danh sách hợp đồng...";

    try {
      const qs = status ? `?status=${encodeURIComponent(status)}` : "";
      const rows = await window.RR6Common.apiFetch(`/api/contracts${qs}`);

      if (!rows || rows.length === 0) {
        if (tbody) tbody.innerHTML = `<tr><td colspan="5" style="text-align:center;">Không có hợp đồng nào.</td></tr>`;
        if (statusBar) statusBar.textContent = "Tìm thấy 0 hợp đồng.";
        return;
      }

      if (tbody) {
        tbody.innerHTML = rows
          .map(
            (r) => `
          <tr>
            <td><strong>#${r.ContractID}</strong></td>
            <td>${r.Status}</td>
            <td>${r.RoomID}</td>
            <td>${r.RenterID}</td>
            <td>
              <a class="btn btn-primary" href="/pages/contract_detail.html?id=${r.ContractID}">
                Xem chi tiết
              </a>
            </td>
          </tr>`
          )
          .join("");
      }
      if (statusBar) statusBar.textContent = `Hiển thị ${rows.length} hợp đồng.`;
    } catch (err) {
      if (tbody) tbody.innerHTML = "";
      if (statusBar) statusBar.textContent = `Lỗi: ${err.message}`;
    }
  }

  function renderLayout() {
    const area = document.getElementById("contracts-list-area");
    if (!area) return;

    const filterBtns = STATUS_OPTIONS.map(
      (opt) =>
        `<button type="button" class="btn ${currentFilter === opt.value ? "btn-primary" : ""}" data-status="${opt.value}">${opt.label}</button>`
    ).join(" ");

    area.innerHTML = `
      <div style="margin-bottom: 12px; display: flex; gap: 8px; flex-wrap: wrap; align-items: center;">
        <strong>Lọc trạng thái:</strong>
        ${filterBtns}
      </div>
      <p id="us01-msg" class="muted" style="margin-bottom: 10px;"></p>
      <div style="overflow-x: auto;">
        <table style="width: 100%; border-collapse: collapse;">
          <thead>
            <tr style="text-align: left; border-bottom: 1px solid #ddd;">
              <th style="padding: 8px;">Mã HĐ</th>
              <th style="padding: 8px;">Trạng thái</th>
              <th style="padding: 8px;">Mã Phòng</th>
              <th style="padding: 8px;">Mã Khách thuê</th>
              <th style="padding: 8px;">Thao tác</th>
            </tr>
          </thead>
          <tbody id="us01-tbody"></tbody>
        </table>
      </div>
    `;

    area.querySelectorAll("button[data-status]").forEach((btn) => {
      btn.addEventListener("click", () => {
        currentFilter = btn.dataset.status;
        renderLayout();
        loadContracts(currentFilter);
      });
    });
  }

  async function init() {
    await window.RR6Common.renderUserSwitcher("user-switcher", "current-user-status");
    renderLayout();
    await loadContracts(currentFilter);

    const switcher = document.getElementById("user-switcher");
    if (switcher) {
      switcher.addEventListener("click", (e) => {
        if (e.target.closest("button[data-uid]")) {
          setTimeout(() => loadContracts(currentFilter), 150);
        }
      });
    }
  }

  document.addEventListener("DOMContentLoaded", init);
})();