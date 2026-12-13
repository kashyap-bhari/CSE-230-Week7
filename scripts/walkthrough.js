require('dotenv').config();

const baseUrl = `http://127.0.0.1:${Number(process.env.PORT) || 3001}/api/tasks`;
const jsonHeaders = { 'Content-Type': 'application/json' };

async function request(path = '', options = {}) {
  const response = await fetch(`${baseUrl}${path}`, options);
  let body = null;
  if (response.status !== 204) body = await response.json();
  return { response, body };
}

function show(label, status, note = '') {
  console.log(`${label.padEnd(20)} ${status}${note ? `  ${note}` : ''}`);
}

async function main() {
  let taskId;
  console.log(`Collaborative To-Do API walkthrough (${baseUrl})\n`);

  try {
    let result = await request('', {
      method: 'POST',
      headers: jsonHeaders,
      body: JSON.stringify({ title: 'Walkthrough sample task', description: 'Temporary demo record' })
    });
    taskId = result.body?.id;
    show('POST create', result.response.status, taskId ? `id=${taskId}` : 'id missing');
    if (result.response.status !== 201 || !taskId) throw new Error('Create did not return 201 and a task id');

    result = await request();
    show('GET all', result.response.status, `tasks=${Array.isArray(result.body) ? result.body.length : 'invalid response'}`);

    result = await request('?completed=false');
    show('GET filtered', result.response.status, `matches=${Array.isArray(result.body) && result.body.some(task => task.id === taskId)}`);

    result = await request(`/${taskId}`);
    show('GET one', result.response.status, `matches=${result.body?.id === taskId}`);

    result = await request(`/${taskId}`, {
      method: 'PATCH',
      headers: jsonHeaders,
      body: JSON.stringify({ isCompleted: true })
    });
    show('PATCH update', result.response.status, `completed=${result.body?.isCompleted}`);

    result = await request('', {
      method: 'POST',
      headers: jsonHeaders,
      body: JSON.stringify({ description: 'Missing required title' })
    });
    show('POST invalid title', result.response.status, result.body?.error || '');

    result = await request(`/${taskId}`, { method: 'DELETE' });
    show('DELETE', result.response.status, 'temporary record removed');
    taskId = undefined;

    result = await request('/not-an-object-id');
    show('GET invalid id', result.response.status, result.body?.error || '');

    result = await request('/000000000000000000000000');
    show('GET missing task', result.response.status, result.body?.error || '');
  } finally {
    if (taskId) await request(`/${taskId}`, { method: 'DELETE' }).catch(() => {});
  }
}

main().catch(error => {
  console.error('Walkthrough failed:', error.message);
  process.exitCode = 1;
});
