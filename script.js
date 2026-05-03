window.onload = async function () {

  const res = await fetch("http://127.0.0.1:5000/data");
  const data = await res.json();

  const ctx = document.getElementById('chart');

  new Chart(ctx, {
    type: 'scatter',
    data: {
      datasets: [{
        label: 'Customers',
        data: data.map(d => ({
          x: d["Annual Income (k$)"],
          y: d["Spending Score (1-100)"]
        })),
        backgroundColor: '#26c6da',
        pointRadius: 3
      }]
    },
    options: {
      responsive: true,
      animation: {
        duration: 1000
      }
    }
  });
};