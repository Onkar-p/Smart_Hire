 var pw = document.getElementById("password");
    var toggle = document.getElementById("toggle-pw");

    toggle.addEventListener("click", function () {
        var show = pw.type === "password";
        pw.type = show ? "text" : "password";
        toggle.textContent = show ? "Hide" : "Show";
        toggle.setAttribute("aria-label", show ? "Hide password" : "Show password");
        toggle.setAttribute("aria-pressed", String(show));
        pw.focus();
    });

    // Prevent double submits and show progress
    var form = document.getElementById("login-form");
    var btn = document.getElementById("submit-btn");

    form.addEventListener("submit", function () {
        btn.disabled = true;
        btn.textContent = "Signing in…";
    });

    // Reset the button if the user comes back with the browser's back button
    window.addEventListener("pageshow", function (e) {
        if (e.persisted) {
            btn.disabled = false;
            btn.textContent = "Sign in";
        }
    });