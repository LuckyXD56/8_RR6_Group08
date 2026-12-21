/**
 * US06: Quản lý nội thất / trang thiết bị trong biên bản bàn giao (BR05, BR06)
 * Gắn vào vùng #items-area trên trang contract_detail.html
 * Phụ trách: Lê Thị Mỹ Châu (MSSV: 3120224016)
 */
(function () {
  function getHandoverIdFromContext() {
    const params = new URLSearchParams(window.location.search);
    return params.get("hid") || params.get("handover_id") || window.CURRENT_HANDOVER_ID || null;
  }

  async function loadAndRenderItems(handoverId) {
    const area = document.getElementById("items-area");
    if (!area) return;

    if (!handoverId) {
      area.innerHTML = `
        <h3>US06: Thiết bị trong biên bản bàn giao</h3>
        <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap; margin-bottom:8px;">
          <label for="us06-hid-input"><strong>Nhập HandoverID:</strong></label>
          <input id="us06-hid-input" type="number" min="1" placeholder="Ví dụ: 5" style="padding:6px; width:120px;" />
          <button type="button" id="us06-load-btn" class="btn btn-primary">Tải danh sách</button>
        </div>
        <p id="us06-msg" class="muted">Mẹo: thêm <code>?hid=5</code> trên URL hoặc nhập HandoverID để quản lý thiết bị.</p>
      `;
      area.querySelector("#us06-load-btn").addEventListener("click", () => {
        const val = area.querySelector("#us06-hid-input").value.trim();
        if (val) loadAndRenderItems(Number(val));
      });
      return;
    }

    try {
      const data = await window.RR6Common.apiFetch(`/api/handovers/${handoverId}/items`);
      const signed = Boolean(data.is_renter_signed);
      const items = data.items || [];

      const rowsHtml =
        items.length === 0
          ? `<tr><td colspan="5" style="text-align:center; padding:8px;">Chưa có thiết bị nào.</td></tr>`
          : items
              .map(
                (it) => `
          <tr>
            <td style="padding:6px;">#${it.ItemID}</td>
            <td style="padding:6px;"><input type="text" class="it-name" data-id="${it.ItemID}" value="${it.ItemName}" ${signed ? "disabled" : ""} /></td>
            <td style="padding:6px;"><input type="text" class="it-cond" data-id="${it.ItemID}" value="${it.ItemCondition}" ${signed ? "disabled" : ""} /></td>
            <td style="padding:6px;"><input type="number" min="1" class="it-qty" data-id="${it.ItemID}" value="${it.Quantity}" style="width:70px;" ${signed ? "disabled" : ""} /></td>
            <td style="padding:6px;">
              ${
                signed
                  ? `<span class="muted">Đã khóa (BR05)</span>`
                  : `<button type="button" class="btn btn-primary btn-save-item" data-id="${it.ItemID}">Lưu</button>
                     <button type="button" class="btn btn-del-item" data-id="${it.ItemID}">Xóa</button>`
              }
            </td>
          </tr>`
              )
              .join("");

      area.innerHTML = `
        <h3>US06: Thiết bị bàn giao (Biên bản #${data.handover_id} – HĐ #${data.contract_id})</h3>
        <p class="muted" style="margin-bottom:8px;">
          Trạng thái ký: <strong>${signed ? "Khách đã ký (Chỉ xem – BR05)" : "Chưa ký (Có thể thêm/sửa/xóa)"}</strong>
        </p>
        <p id="us06-msg" class="muted" style="margin-bottom:8px;"></p>

        ${
          signed
            ? ""
            : `
        <form id="us06-add-form" style="display:flex; gap:8px; flex-wrap:wrap; margin-bottom:12px;">
          <input type="text" id="new-item-name" placeholder="Tên thiết bị" required style="padding:6px;" />
          <input type="text" id="new-item-cond" placeholder="Tình trạng (Tốt/Mới...)" required style="padding:6px;" />
          <input type="number" id="new-item-qty" min="1" value="1" required style="padding:6px; width:80px;" />
          <button type="submit" class="btn btn-primary">+ Thêm thiết bị</button>
        </form>`
        }

        <div style="overflow-x:auto;">
          <table style="width:100%; border-collapse:collapse;">
            <thead>
              <tr style="text-align:left; border-bottom:1px solid #ddd;">
                <th style="padding:6px;">ID</th>
                <th style="padding:6px;">Tên thiết bị</th>
                <th style="padding:6px;">Tình trạng</th>
                <th style="padding:6px;">Số lượng</th>
                <th style="padding:6px;">Thao tác</th>
              </tr>
            </thead>
            <tbody>${rowsHtml}</tbody>
          </table>
        </div>
      `;

      const msgEl = area.querySelector("#us06-msg");
      const addForm = area.querySelector("#us06-add-form");
      if (addForm) {
        addForm.addEventListener("submit", async (e) => {
          e.preventDefault();
          try {
            await window.RR6Common.apiFetch(`/api/handovers/${handoverId}/items`, {
              method: "POST",
              body: JSON.stringify({
                item_name: area.querySelector("#new-item-name").value.trim(),
                item_condition: area.querySelector("#new-item-cond").value.trim(),
                quantity: Number(area.querySelector("#new-item-qty").value),
              }),
            });
            await loadAndRenderItems(handoverId);
          } catch (err) {
            if (msgEl) msgEl.textContent = `Lỗi: ${err.message}`;
          }
        });
      }

      area.querySelectorAll(".btn-save-item").forEach((btn) => {
        btn.addEventListener("click", async () => {
          const id = btn.dataset.id;
          const name = area.querySelector(`.it-name[data-id="${id}"]`).value.trim();
          const cond = area.querySelector(`.it-cond[data-id="${id}"]`).value.trim();
          const qty = Number(area.querySelector(`.it-qty[data-id="${id}"]`).value);
          try {
            await window.RR6Common.apiFetch(`/api/items/${id}`, {
              method: "PUT",
              body: JSON.stringify({ item_name: name, item_condition: cond, quantity: qty }),
            });
            if (msgEl) msgEl.textContent = `Đã cập nhật thiết bị #${id}.`;
          } catch (err) {
            if (msgEl) msgEl.textContent = `Lỗi: ${err.message}`;
          }
        });
      });

      area.querySelectorAll(".btn-del-item").forEach((btn) => {
        btn.addEventListener("click", async () => {
          const id = btn.dataset.id;
          try {
            await window.RR6Common.apiFetch(`/api/items/${id}`, { method: "DELETE" });
            await loadAndRenderItems(handoverId);
          } catch (err) {
            if (msgEl) msgEl.textContent = `Lỗi: ${err.message}`;
          }
        });
      });
    } catch (err) {
      area.innerHTML = `
        <h3>US06: Thiết bị bàn giao</h3>
        <p class="muted">Lỗi: ${err.message}</p>
      `;
    }
  }

  // Khi bấm từ Danh sách hợp đồng vào, tự động lấy đúng HandoverID của hợp đồng đó
  document.addEventListener("rr6:contractLoaded", (e) => {
    const handover = e.detail && e.detail.handover;
    if (handover && handover.HandoverID) {
      loadAndRenderItems(handover.HandoverID);
    } else {
      const area = document.getElementById("items-area");
      if (area) {
        area.innerHTML = `
          <h3>US06: Thiết bị trong biên bản bàn giao</h3>
          <p class="muted">Hợp đồng này chưa có biên bản bàn giao. Hãy lập biên bản ở mục trên trước.</p>
        `;
      }
    }
  });

  // Nếu URL có sẵn ?hid=... hoặc ?handover_id=... thì tải ngay
  document.addEventListener("DOMContentLoaded", () => {
    const hid = getHandoverIdFromContext();
    if (hid) loadAndRenderItems(hid);
  });
})();