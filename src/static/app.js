const STATUS_META = {
  "On-going": { label: "On-going (Đang diễn ra)", cls: "badge-ongoing" },
  "Delivered": { label: "Delivered (Đã bàn giao)", cls: "badge-delivered" },
  "Completed": { label: "Completed (Hoàn tất)", cls: "badge-completed" },
};

const state = {
  statusFilter: "",
  selectedContractId: null,
  contracts: [],
};

function escapeHtml(val) {
  if (val === null || val === undefined) return "";
  return String(val)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

function formatMoney(num) {
  return `${Number(num || 0).toLocaleString("vi-VN")} đ`;
}

function formatDate(dStr) {
  if (!dStr) return "";
  const [datePart, timePart] = String(dStr).split(" ");
  const parts = datePart.split("-");
  if (parts.length !== 3) return dStr;
  return `${parts[2]}/${parts[1]}/${parts[0]}${timePart ? " " + timePart.slice(0, 5) : ""}`;
}

function renderStatusBadge(status) {
  const meta = STATUS_META[status] || { label: status, cls: "badge-muted" };
  return `<span class="badge ${meta.cls}">${escapeHtml(meta.label)}</span>`;
}

async function fetchJson(url) {
  const res = await fetch(url);
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(data.error || "Không thể tải dữ liệu từ máy chủ.");
  }
  return data;
}

async function loadContracts() {
  const errEl = document.getElementById("list-error");
  const emptyEl = document.getElementById("list-empty");
  const tableEl = document.getElementById("contracts-table");
  const tbody = document.getElementById("contracts-tbody");

  errEl.classList.add("hidden");

  try {
    const url = state.statusFilter
      ? `/api/contracts?status=${encodeURIComponent(state.statusFilter)}`
      : "/api/contracts";
    const data = await fetchJson(url);
    state.contracts = data.contracts || [];

    if (state.contracts.length === 0) {
      tableEl.classList.add("hidden");
      emptyEl.classList.remove("hidden");
      return;
    }

    emptyEl.classList.add("hidden");
    tableEl.classList.remove("hidden");

    tbody.innerHTML = state.contracts
      .map((c) => {
        const selectedClass = state.selectedContractId === c.ContractID ? "selected" : "";
        const hoBadge = c.HasHandover
          ? `<span class="badge badge-completed">Đã có biên bản</span>`
          : `<span class="badge badge-muted">Chưa có biên bản</span>`;
        return `
          <tr class="clickable-row ${selectedClass}" onclick="selectContract(${c.ContractID})">
            <td><strong>#${c.ContractID}</strong></td>
            <td>${escapeHtml(c.RoomName)}</td>
            <td>${escapeHtml(c.RenterName)}</td>
            <td>${escapeHtml(formatDate(c.StartDate))} → ${escapeHtml(formatDate(c.EndDate))}</td>
            <td>${renderStatusBadge(c.Status)}</td>
            <td>${hoBadge}</td>
            <td><button type="button" class="btn" onclick="event.stopPropagation(); selectContract(${c.ContractID})">Xem chi tiết</button></td>
          </tr>
        `;
      })
      .join("");
  } catch (err) {
    tableEl.classList.add("hidden");
    emptyEl.classList.add("hidden");
    errEl.textContent = err.message;
    errEl.classList.remove("hidden");
  }
}

window.selectContract = async function (contractId) {
  state.selectedContractId = contractId;
  loadContracts();

  const card = document.getElementById("detail-card");
  const errEl = document.getElementById("detail-error");
  const contentEl = document.getElementById("detail-content");

  card.classList.remove("hidden");
  errEl.classList.add("hidden");
  document.getElementById("detail-title").textContent = `US02: Chi tiết hợp đồng #${contractId}`;

  try {
    const data = await fetchJson(`/api/contracts/${contractId}`);
    const c = data.contract;

    document.getElementById("detail-status-badge").innerHTML = renderStatusBadge(c.Status);

    const paymentRows = (c.payments || []).length
      ? c.payments
          .map(
            (p) => `
            <tr>
              <td>#${p.PaymentID}</td>
              <td>${escapeHtml(formatMoney(p.Amount))}</td>
              <td>${escapeHtml(formatDate(p.PaymentDate))}</td>
              <td><span class="badge ${p.PaymentStatus === "Paid" ? "badge-completed" : "badge-ongoing"}">${escapeHtml(p.PaymentStatus)}</span></td>
              <td>${escapeHtml(p.PaymentNote || "")}</td>
            </tr>
          `
          )
          .join("")
      : `<tr><td colspan="5" style="text-align:center;color:var(--text-muted);">Chưa có khoản thanh toán nào.</td></tr>`;

    let handoverHtml = "";
    if (!c.handover) {
      handoverHtml = `<div class="empty">Hợp đồng này hiện chưa có biên bản bàn giao (phần biên bản để trống).</div>`;
    } else {
      const ho = c.handover;
      const itemRows = (c.handover_items || []).length
        ? c.handover_items
            .map(
              (it, idx) => `
              <tr>
                <td>${idx + 1}</td>
                <td>${escapeHtml(it.ItemName)}</td>
                <td>${escapeHtml(it.ItemCondition)}</td>
                <td>${it.Quantity}</td>
              </tr>
            `
            )
            .join("")
        : `<tr><td colspan="4" style="text-align:center;color:var(--text-muted);">Chưa ghi nhận thiết bị bàn giao.</td></tr>`;

      handoverHtml = `
        <div class="kv-list" style="margin-bottom:12px;">
          <span class="kv-label">Mã biên bản:</span><span>#${ho.HandoverID}</span>
          <span class="kv-label">Nhân viên lập:</span><span>${escapeHtml(ho.StaffName)}</span>
          <span class="kv-label">Ngày bàn giao:</span><span>${escapeHtml(formatDate(ho.HandoverDate))}</span>
          <span class="kv-label">Chỉ số nước:</span><span>${ho.WaterMeter} m³</span>
          <span class="kv-label">Chỉ số điện:</span><span>${ho.ElectricMeter} kWh</span>
          <span class="kv-label">Khách xác nhận:</span><span>${ho.IsRenterSigned ? '<span class="badge badge-completed">Đã ký xác nhận</span>' : '<span class="badge badge-ongoing">Chưa ký</span>'}</span>
          <span class="kv-label">Ghi chú:</span><span>${escapeHtml(ho.HandoverNotes || "(Không có)")}</span>
        </div>
        <div class="table-wrap">
          <table class="data-table" style="background:#ffffff;">
            <thead>
              <tr>
                <th style="width:55px;">STT</th>
                <th>Tên thiết bị / Nội thất</th>
                <th>Tình trạng bàn giao</th>
                <th style="width:90px;">Số lượng</th>
              </tr>
            </thead>
            <tbody>${itemRows}</tbody>
          </table>
        </div>
      `;
    }

    contentEl.innerHTML = `
      <div class="info-box">
        <h3>Thông tin khách thuê (RR2)</h3>
        <div class="kv-list">
          <span class="kv-label">Mã khách thuê:</span><span>#${c.renter.UserID}</span>
          <span class="kv-label">Họ và tên:</span><span><strong>${escapeHtml(c.renter.FullName)}</strong></span>
          <span class="kv-label">Số điện thoại:</span><span>${escapeHtml(c.renter.Phone || "-")}</span>
          <span class="kv-label">Email:</span><span>${escapeHtml(c.renter.Email || "-")}</span>
        </div>
      </div>

      <div class="info-box">
        <h3>Thông tin phòng (RR3)</h3>
        <div class="kv-list">
          <span class="kv-label">Phòng:</span><span><strong>${escapeHtml(c.room.RoomName)}</strong> (ID: ${c.room.RoomID})</span>
          <span class="kv-label">Địa chỉ:</span><span>${escapeHtml(c.room.Address)}</span>
          <span class="kv-label">Giá thuê/tháng:</span><span>${escapeHtml(formatMoney(c.room.MonthlyRent))}</span>
          <span class="kv-label">Mô tả:</span><span>${escapeHtml(c.room.Description || "-")}</span>
        </div>
      </div>

      <div class="info-box full">
        <h3>Thông tin thanh toán (RR4)</h3>
        <div class="table-wrap">
          <table class="data-table" style="background:#ffffff;">
            <thead>
              <tr>
                <th>Mã GD</th>
                <th>Số tiền</th>
                <th>Ngày thanh toán</th>
                <th>Trạng thái</th>
                <th>Ghi chú</th>
              </tr>
            </thead>
            <tbody>${paymentRows}</tbody>
          </table>
        </div>
      </div>

      <div class="info-box full">
        <h3>Thông tin biên bản bàn giao (RR6)</h3>
        ${handoverHtml}
      </div>
    `;
  } catch (err) {
    contentEl.innerHTML = "";
    errEl.textContent = err.message;
    errEl.classList.remove("hidden");
  }
};

document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".filter-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.statusFilter = btn.dataset.status;
      document.querySelectorAll(".filter-btn").forEach((b) => b.classList.toggle("active", b === btn));
      loadContracts();
    });
  });

  loadContracts();
});
