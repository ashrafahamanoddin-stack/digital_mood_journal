document.getElementById("loginForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value.trim();
    const message = document.getElementById("message");

    message.textContent = "Processing...";

    try {
        const response = await fetch("http://localhost:8000/auth/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            credentials: "include", 
            body: JSON.stringify({ email, password })
        });

        const result = await response.json();

        if (!response.ok) {
            message.textContent = result.detail || "Login failed.";
            return;
        }

        message.textContent = "Login successful. Redirecting...";
        window.location.href = "/journal";

    } catch (error) {
        message.textContent = "An error occurred during login.";
    }
});
