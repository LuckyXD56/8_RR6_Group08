/**
 * US04: Chuyển trạng thái hợp đồng Delivered -> Completed
 * Phụ trách: Phimmasone Khamphouvanh (chỉ người phụ trách sửa file này)
 * Vùng gắn kết trên trang chi tiết hợp đồng: #complete-area
 */
(function () {
  function renderCompleteArea(contract, currentUser, onCompleted) {
    const area = document.getElementById("complete-area");
    if (!area) return;

    area.innerHTML = "";
    if (!contract || !currentUser) return;

    const status = contract.status || contract.Status;
    const role = currentUser.Role || currentUser.role;
    const contractId = contract.contract_id || contract.ContractID;

    // Nút "Hoàn tất hợp đồng" chỉ hiện khi hợp đồng đang Delivered và người dùng là Admin/Staff
    if (status !== "Delivered" || (role !== "Admin" && role !== "Staff")) {
      return;
    }

    const wrap = document.createElement("div");
    wrap.style.display = "flex";
    wrap.style.alignItems = "center";
    wrap.style.gap = "12px";

    const btn = document.createElement("button");
    btn.type = "button";
    btn.id = "btn-complete-contract";
    btn.className = "btn btn-success";
    btn.textContent = "Hoàn tất hợp đồng";

    const msg = document.createElement("span");
    msg.id = "complete-message";

    btn.addEventListener("click", async () => {
      btn.disabled = true;
      msg.className = "";
      msg.textContent = "Đang xử lý...";

      try {
        const result = await window.RR6Common.apiFetch(`/api/contracts/${contractId}/complete`, {
          method: "POST",
        });
        msg.className = "msg-ok";
        msg.textContent = result.message || "Hoàn tất hợp đồng thành công.";
        btn.style.display = "none";
        if (typeof onCompleted === "function") {
          onCompleted(result);
        }
      } catch (err) {
        btn.disabled = false;
        msg.className = "msg-err";
        msg.textContent = err.message;
      }
    });

    wrap.appendChild(btn);
    wrap.appendChild(msg);
    area.appendChild(wrap);
  }

  document.addEventListener("rr6:contractLoaded", (e) => {
    const detail = e.detail || {};
    const contract = detail.contract || detail;
    const user = window.RR6Common ? window.RR6Common.getCurrentUser() : null;
    renderCompleteArea(contract, user, () => {
      setTimeout(() => window.location.reload(), 600);
    });
  });

  window.RR6Complete = {
    renderCompleteArea,
  };
})();
