document.addEventListener("DOMContentLoaded", () => {
  const checkboxes = document.querySelectorAll("li input[type='checkbox']");
  checkboxes.forEach(cb => {
    // Save state in localStorage
    cb.addEventListener("change", () => {
      localStorage.setItem(cb.parentElement.textContent.trim(), cb.checked);
    });
    // Load saved state
    const saved = localStorage.getItem(cb.parentElement.textContent.trim());
    if (saved === "true") cb.checked = true;
  });
});
