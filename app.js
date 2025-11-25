async function runTask(payload) {
  const res = await fetch('/api/run', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  });
  return res.json();
}

document.getElementById('run-move').addEventListener('click', async () => {
  const out = document.getElementById('move-output');
  out.textContent = 'Running...';
  const r = await runTask({ task: 'move_jpgs' });
  out.textContent = JSON.stringify(r, null, 2);
});

document.getElementById('run-extract').addEventListener('click', async () => {
  const out = document.getElementById('extract-output');
  out.textContent = 'Running...';
  const r = await runTask({ task: 'extract_emails' });
  out.textContent = JSON.stringify(r, null, 2);
});

document.getElementById('run-scrape').addEventListener('click', async () => {
  const out = document.getElementById('scrape-output');
  const url = document.getElementById('scrape-url').value;
  out.textContent = 'Running...';
  const r = await runTask({ task: 'scrape_title', url });
  out.textContent = JSON.stringify(r, null, 2);
});
