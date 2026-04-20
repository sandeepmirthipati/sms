document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".alert").forEach((element) => {
        setTimeout(() => element.classList.add("show"), 100);
    });
});
