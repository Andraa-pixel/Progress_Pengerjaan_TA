const ctx = document.getElementById('myChart').getContext('2d');
const gradient = ctx.createLinearGradient(0,0,0,400);
gradient.addColorStop(0,'rgba(79,70,229,0.8)');
gradient.addColorStop(1,'rgba(79,70,229,0.1)');
dataset.backgroundColor = gradient;

new Chart(ctx, {
    type: 'line',
    data: {
        labels: [...],
        datasets: [{
            label: 'Barang Masuk',
            data: [...],
            backgroundColor: gradient,
            borderColor: '#4f46e5',
            borderWidth: 2,
            tension: 0.4, // smooth curve
            fill: true
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: { display: true, position: 'top' },
            tooltip: { mode: 'index', intersect: false }
        },
        scales: {
            x: { grid: { color: '#f3f4f6' }, ticks: { color: '#6b7280' } },
            y: { grid: { color: '#f3f4f6' }, ticks: { color: '#6b7280', stepSize: 1 } }
        }
    }
});


