
const form = document.getElementById("applicationForm");

form.addEventListener("submit", async function (event) {
    event.preventDefault();

    const formData = new FormData(form);

    try {
        const response = await fetch(
            "http://localhost:5678/webhook-test/smarthire-application",
            {
                method: "POST",
                body: formData
            }
        );

        if (response.ok) {
            alert("Application submitted successfully!");
            form.reset();
        } else {
            alert("Application submission failed. Please try again.");
        }

    } catch (error) {
        alert("Unable to connect to SmartHire AI server.");
        console.error(error);
    }
});

function updateDashboard(total, shortlisted, pending) {
    document.getElementById("totalApplications").textContent = total;

    document.getElementById("shortlisted").textContent = shortlisted;

    document.getElementById("pendingReview").textContent = pending;
}

async function loadDashboard() {
    try {
        const response = await fetch(
            "http://localhost:5678/webhook/dashboard-stats"
        );

        if (!response.ok) {
            throw new Error("Unable to load dashboard data");
        }

        const data = await response.json();

        updateDashboard(
            data.totalApplications,
            data.shortlisted,
            data.pendingReview
        );

    } catch (error) {
        console.error("Dashboard Error:", error);
    }
}

loadDashboard();
