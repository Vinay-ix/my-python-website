// async function fetchAlerts() {
//     const response = await fetch('/get_alerts');
//     const data = await response.json();

//     const activeContainer = document.getElementById('active-alerts');
//     const historyContainer = document.getElementById('alert-history');

//     activeContainer.innerHTML = '';
//     historyContainer.innerHTML = '';

//     function createCard(alert, isActive = true) {
//         const div = document.createElement('div');
//         div.className = 'alert-card' + (isActive ? ' active' : ' history');
//         div.innerHTML = `
//             <strong>${alert.name} (ID: ${alert.patient_id})</strong>
//             <span>Bed/Ward: ${alert.bed} / ${alert.ward}</span>
//             <span>Emergency: ${alert.emergency_type}</span>
//             <span>Time: ${alert.time}</span>
//         `;
//         return div;
//     }

//     // Active alerts
//     data.active.forEach(alert => {
//         const card = createCard(alert, true);
//         activeContainer.appendChild(card);

//         // Remove after 30 seconds
//         setTimeout(() => {
//             fetch(`/remove_alert/${alert.patient_id}`, { method: 'POST' });
//         }, 30000);
//     });

//     // History alerts
//     data.history.forEach(alert => {
//         const card = createCard(alert, false);
//         historyContainer.appendChild(card);
//     });
// }

// // Update every second
// setInterval(fetchAlerts, 1000);
// fetchAlerts();


async function fetchAlerts() {
    try {
        const response = await fetch("/alerts_json");
        const alerts = await response.json();

        const tbody = document.getElementById("alertTableBody");
        tbody.innerHTML = ""; // Clear existing rows

        if (alerts.length === 0) {
            tbody.innerHTML = "<tr><td colspan='7'>No active alerts</td></tr>";
            return;
        }

        alerts.forEach(alert => {
            const row = document.createElement("tr");
            row.innerHTML = `
                <td>${alert.patient_id || "-"}</td>
                <td>${alert.name || "-"}</td>
                <td>${alert.bed_no || "-"}</td>
                <td>${alert.ward_no || "-"}</td>
                <td>${alert.temperature || "-"}</td>
                <td>${alert.bp || "-"}</td>
                <td style="color:red;font-weight:bold;">${alert.emergency || "-"}</td>
            `;
            tbody.appendChild(row);
        });

    } catch (err) {
        console.error("Error fetching alerts:", err);
    }
}

// Fetch alerts every 3 seconds
setInterval(fetchAlerts, 3000);
fetchAlerts();
