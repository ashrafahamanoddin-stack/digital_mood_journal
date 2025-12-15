document.getElementById("registerForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value.trim();
    const full_name = document.getElementById("full_name").value.trim();

    if (!email || !password || !full_name) {
        alert("All fields are required.");
        return;
    }

    try {
        const response = await fetch("http://localhost:8000/auth/register", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ email, password, full_name })
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.detail || "Registration failed.");
            return;
        }

        alert("Registration successful! Please login.");
        window.location.href = "/login";

    } catch (error) {
        alert("An error occurred during registration.");
    }
});
