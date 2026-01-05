function startCountdown(ticketId, timeRemaining) {
    // Find the element within the specific card context or by a stricter selector if IDs aren't unique enough (they are here)
    // Actually in my template I didn't give unique ID to the H4, I gave class 'timer' and data attr.
    // Finding specific element:
    const timerElement = document.querySelector(`.timer[data-ticket-id="${ticketId}"]`);
    if (!timerElement) return;

    const interval = setInterval(() => {
        if (timeRemaining <= 0) {
            clearInterval(interval);
            timerElement.textContent = 'EXPIRED';
            timerElement.classList.remove('text-danger', 'text-warning');
            timerElement.classList.add('text-secondary');
            // optionally reload
            if (confirm("Ticket Expired. Reload to move to history?")) location.reload();
            return;
        }

        const minutes = Math.floor(timeRemaining / 60);
        const seconds = timeRemaining % 60;
        timerElement.textContent = `${minutes}m ${seconds}s`;

        if (timeRemaining <= 300) { // 5 mins
            timerElement.classList.add('text-danger');
        } else {
            timerElement.classList.remove('text-danger');
        }

        timeRemaining--;
    }, 1000);
}

document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('[data-time-remaining]').forEach(timer => {
        const ticketId = timer.dataset.ticketId;
        const timeRemaining = parseInt(timer.dataset.timeRemaining);
        startCountdown(ticketId, timeRemaining);
    });
});
