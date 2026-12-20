(function () {
  async function loadContractDetail() {
    const container = document.getElementById("detail-info");
    if (!container) return;

    const params = new URLSearchParams(window.location.search);
    const contractId = params.get("id");
    if (!contractId) {
      container.innerHTML = '<p class="error">Thiếu mã hợp đồng trên URL.</p>';
      return;
    }

    try {
      const data = await window.RR6Common.apiFetch(`/api/contracts/${contractId}`);
      const { contract, payments = [], handover = null } = data;
      window.RR6ContractDetail = data;

      const paymentsHtml = payments.length
        ? `<ul>${payments.map((p) => `<li>#${p.PaymentID} — ${p.Amount} — ${p.PaymentStatus} (${p.PaymentDate})${p.PaymentNote ? " — " + p.PaymentNote : ""}</li>`).join("")}</ul>`
        : "<p>Chưa có khoản thanh toán.</p>";

      const handoverHtml = handover
        ? `<div class="card"><h3>Biên bản bàn giao #${handover.HandoverID}</h3><p><strong>Ngày bàn giao:</strong> ${handover.HandoverDate}</p><p><strong>Chỉ số nước:</strong> ${handover.WaterMeter}</p><p><strong>Chỉ số điện:</strong> ${handover.ElectricMeter}</p><p><strong>Ghi chú:</strong> ${handover.HandoverNotes || ""}</p><p><strong>Trạng thái ký:</strong> ${handover.IsRenterSigned ? "Đã ký" : "Chưa ký"}</p></div>`
        : "<p><em>Chưa có biên bản bàn giao.</em></p>";

      container.innerHTML = `<div class="card"><h2>Hợp đồng #${contract.ContractID}</h2><p><strong>Trạng thái:</strong> ${contract.Status}</p><p><strong>Khách thuê:</strong> ${contract.RenterName} (${contract.RenterPhone || ""})</p><p><strong>Phòng:</strong> ${contract.RoomName} — ${contract.RoomAddress || ""}</p><h3>Thanh toán</h3>${paymentsHtml}${handoverHtml}</div>`;
      document.dispatchEvent(new CustomEvent("rr6:contractLoaded", { detail: data }));
    } catch (err) {
      container.innerHTML = `<p class="error">${err.message}</p>`;
    }
  }
  document.addEventListener("DOMContentLoaded", loadContractDetail);
})();
