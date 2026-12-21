/**
 * Tiện ích frontend dùng chung (Home Rent - Phân hệ RR6 - Nhóm 08).
 * Cung cấp `apiFetch` gửi kèm header `X-User-Id` và quản lý người dùng mô phỏng.
 */
(function () {
  const STORAGE_KEY = "rr6_current_user";

  function getCurrentUser() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      return raw ? JSON.parse(raw) : null;
    } catch {
      return null;
    }
  }

  function setCurrentUser(user) {
    if (user) {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(user));
    } else {
      localStorage.removeItem(STORAGE_KEY);
    }
  }

  async function apiFetch(url, options = {}) {
    const user = getCurrentUser();
    const headers = {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    };
    if (user && user.UserID) {
      headers["X-User-Id"] = String(user.UserID);
    }

    const res = await fetch(url, { ...options, headers });
    const payload = await res.json().catch(() => ({}));
    if (!res.ok || payload.ok === false) {
      throw new Error(payload.error || `Lỗi HTTP ${res.status}`);
    }
    return payload.data !== undefined ? payload.data : payload;
  }

  async function renderUserSwitcher(containerId, statusId, options = {}) {
    const container = document.getElementById(containerId);
    const statusEl = document.getElementById(statusId);
    if (!container) return;

    try {
      let users = await apiFetch("/api/users");

      // Nếu truyền filterRole (ví dụ "Renter") thì chỉ giữ lại đúng vai trò đó
      if (options.filterRole) {
        users = users.filter(
          (u) => String(u.Role).toLowerCase() === String(options.filterRole).toLowerCase()
        );
      }

      if (!getCurrentUser() && users.length > 0) {
        const defaultUser = options.filterRole
          ? users[0]
          : users.find((u) => u.Role === "Staff") || users[0];
        setCurrentUser(defaultUser);
      }

      const current = getCurrentUser();
      if (statusEl && current) {
        statusEl.textContent = `Đang đăng nhập: ${current.FullName} (UserID=${current.UserID}, Role=${current.Role})`;
      }

      container.innerHTML = users
        .map(
          (u) =>
            `<button type="button" class="btn ${current && current.UserID === u.UserID ? "btn-primary" : ""}" data-uid="${u.UserID}">${u.FullName} (${u.Role})</button>`
        )
        .join("");

      container.querySelectorAll("button[data-uid]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const picked = users.find((u) => String(u.UserID) === btn.dataset.uid);
          setCurrentUser(picked);

          if (typeof options.onUserPicked === "function") {
            options.onUserPicked(picked);
            return;
          }

          if (window.location.pathname.includes("/pages/")) {
            window.location.reload();
          } else {
            renderUserSwitcher(containerId, statusId, options);
          }
        });
      });
    } catch (err) {
      if (statusEl) statusEl.textContent = err.message;
    }
  }

  window.RR6Common = {
    getCurrentUser,
    setCurrentUser,
    apiFetch,
    renderUserSwitcher,
  };
})();