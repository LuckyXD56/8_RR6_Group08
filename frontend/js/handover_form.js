(function () {
  function renderForm(detail) {
    const container = document.getElementById("handover-form-area");
    if (!container) return;

    const user = window.RR6Common.getCurrentUser();
    const role = user ? user.Role : "";
    const contract = detail && detail.contract;
    const handover = detail && detail.handover;

    if (!contract || contract.Status !== "On-going" || handover || !["Admin", "Staff"].includes(role)) {
      container.innerHTML = "";
      return;
    }

    container.innerHTML = `<div class="card"><h3>Lập biên bản bàn giao</h3><form id="rr6-handover-form"><label>Ngày bàn giao: <input type="datetime-local" id="ho-date" required /></label><br/><label>Chỉ số nước: <input type="number" id="ho-water" step="any" min="0" required /></label><br/><label>Chỉ số điện: <input type="number" id="ho-electric" step="any" min="0" required /></label><br/><label>Ghi chú: <textarea id="ho-notes"></textarea></label><br/><button type="submit" class="btn btn-primary">Lập biên bản</button></form><p id="ho-feedback"></p></div>`;

    const form = document.getElementById("rr6-handover-form");
    const feedback = document.getElementById("ho-feedback");
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      try {
        await window.RR6Common.apiFetch(`/api/contracts/${contract.ContractID}/handover`, {
          method: "POST",
          body: JSON.stringify({
            handover_date: document.getElementById("ho-date").value.replace("T", " ") + ":00",
            water_meter: document.getElementById("ho-water").value,
            electric_meter: document.getElementById("ho-electric").value,
            handover_notes: document.getElementById("ho-notes").value,
          }),
        });
        feedback.className = "success";
        feedback.textContent = "Lập biên bản thành công.";
        window.location.reload();
      } catch (err) {
        feedback.className = "error";
        feedback.textContent = err.message;
      }
    });
  }
  document.addEventListener("rr6:contractLoaded", (e) => renderForm(e.detail));
})();
