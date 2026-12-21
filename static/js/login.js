const password = document.getElementById("password");
const togglePassword = document.getElementById("togglePassword");

togglePassword.addEventListener("click", function () {

    const isHidden = password.type === "password";

    password.type = isHidden ? "text" : "password";

    togglePassword.textContent = isHidden ? "Hide" : "Show";

    togglePassword.setAttribute(
        "aria-label",
        isHidden ? "Hide password" : "Show password"
    );

    togglePassword.setAttribute(
        "aria-pressed",
        String(isHidden)
    );

});


document.getElementById("loginForm").addEventListener("submit", function () {

    const btn = document.getElementById("loginBtn");

    btn.querySelector("span:first-child").textContent = "Signing in...";

    btn.disabled = true;

});
