/** US07: Người thuê xem và ký biên bản bàn giao trong #sign-area.
 * Mở trang chi tiết với tham số ?handover_id=<HandoverID>.
 */
document.addEventListener("DOMContentLoaded", () => {
  const area = document.getElementById("sign-area");
  if (!area || !window.RR6Common) return;
  const user = window.RR6Common.getCurrentUser();
  if (!user || user.Role !== "Renter") { area.innerHTML = ""; return; }
  const hid = new URLSearchParams(window.location.search).get("handover_id");
  if (!hid) {
    area.innerHTML = '<p class="muted">Mở trang với tham số <code>?handover_id=...</code> để xem biên bản bàn giao.</p>';
    return;
  }
  const esc = (v) => String(v ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  async function load() {
    area.innerHTML = "<p>Đang tải biên bản bàn giao...</p>";
    try {
      const d = await RR6Common.apiFetch(`/api/handovers/${encodeURIComponent(hid)}`);
      const rows = (d.items || []).map(x => `<tr><td>${esc(x.item_name)}</td><td>${esc(x.item_condition)}</td><td>${esc(x.quantity)}</td></tr>`).join("");
      area.innerHTML = `<h3>Biên bản bàn giao #${esc(d.handover_id)}</h3>
        <p><b>Mã hợp đồng:</b> ${esc(d.contract_id)}</p><p><b>Nhân viên bàn giao:</b> ${esc(d.staff_name)}</p>
        <p><b>Ngày bàn giao:</b> ${esc(d.handover_date)}</p><p><b>Chỉ số nước:</b> ${esc(d.water_meter)}</p>
        <p><b>Chỉ số điện:</b> ${esc(d.electric_meter)}</p><p><b>Ghi chú:</b> ${esc(d.handover_notes || "Không có")}</p>
        <h4>Danh sách thiết bị</h4><table><thead><tr><th>Tên thiết bị</th><th>Tình trạng</th><th>Số lượng</th></tr></thead>
        <tbody>${rows || '<tr><td colspan="3">Không có thiết bị</td></tr>'}</tbody></table>
        <p>${d.is_renter_signed ? "Biên bản đã được ký xác nhận." : "Biên bản đang chờ bạn ký xác nhận."}</p>
        ${d.is_renter_signed ? "" : '<button type="button" id="btn-sign-handover" class="btn btn-primary">Ký xác nhận</button>'}
        <p id="sign-message" role="status"></p>`;
      const btn = document.getElementById("btn-sign-handover");
      if (btn) btn.addEventListener("click", async () => {
        if (!window.confirm("Bạn xác nhận đã kiểm tra và đồng ý với biên bản bàn giao này?")) return;
        btn.disabled = true;
        try {
          await RR6Common.apiFetch(`/api/handovers/${encodeURIComponent(hid)}/sign`, {method:"POST", body:JSON.stringify({})});
          await load();
        } catch (e) { document.getElementById("sign-message").textContent = e.message; btn.disabled = false; }
      });
    } catch (e) { area.innerHTML = `<p class="error">${esc(e.message)}</p>`; }
  }
  load();
});
