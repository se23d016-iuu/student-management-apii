// HTML элементүүдийг id-аар нь олно
const rowsEl = document.getElementById('rows');
const statusEl = document.getElementById('status');
const searchEl = document.getElementById('search');
const form = document.getElementById('addForm');
const formMsg = document.getElementById('formMsg');

// Хэрэглэгчийн оруулсан текстийг HTML руу аюулгүй оруулна (<script> зэрэг код ажиллахгүй)
const esc = (s) =>
  String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

// Мессеж харуулах: kind = '' | 'ok' | 'error'
function setMsg(el, text, kind = '') {
  el.textContent = text;
  el.className = `msg ${kind}`;
}

// 1) Оюутнуудыг API-аас татаж хүснэгтэд харуулна. q байвал хайлтын API ашиглана.
async function loadStudents(q = '', highlightId = null) {
  const url = q ? `/students/search/${encodeURIComponent(q)}` : '/students';
  try {
    const res = await fetch(url);
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || `HTTP ${res.status}`);
    render(data, highlightId);
    setMsg(statusEl, q ? `"${q}" гэж хайхад ${data.length} оюутан олдлоо` : `Нийт ${data.length} оюутан`);
  } catch (err) {
    rowsEl.innerHTML = '';
    setMsg(statusEl, `Өгөгдөл ачаалж чадсангүй: ${err.message}`, 'error');
  }
}

// 2) Хүснэгтийн мөрүүдийг зурна
function render(students, highlightId) {
  rowsEl.innerHTML = students.map((s) => `
    <tr class="${s.id === highlightId ? 'new' : ''}">
      <td>${s.id}</td>
      <td><strong>${esc(s.name)}</strong></td>
      <td>${s.age}</td>
      <td>${esc(s.student_code || '—')}</td>
      <td>${esc(s.major || '—')}</td>
      <td>${esc(s.email || '—')}</td>
      <td>${esc(s.created_at.slice(0, 10))}</td>
    </tr>`).join('');
}

// 3) Хайлт: бичиж дуусаад 300мс хүлээгээд хайна (үсэг бүрт API дуудахгүй)
let timer;
searchEl.addEventListener('input', () => {
  clearTimeout(timer);
  timer = setTimeout(() => loadStudents(searchEl.value.trim()), 300);
});

// 4) Шинэ оюутан нэмэх: формын утгуудыг JSON болгон POST хийнэ
form.addEventListener('submit', async (e) => {
  e.preventDefault();                                     // хуудас дахин ачаалахаас сэргийлнэ
  const btn = form.querySelector('button');
  const body = Object.fromEntries(new FormData(form));    // { name: '...', age: '21', ... }
  btn.disabled = true;
  try {
    const res = await fetch('/students', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || `HTTP ${res.status}`);
    setMsg(formMsg, `${data.name} амжилттай нэмэгдлээ`, 'ok');
    form.reset();
    searchEl.value = '';
    loadStudents('', data.id);                            // жагсаалтыг шинэчилж, шинэ мөрийг тодруулна
  } catch (err) {
    setMsg(formMsg, `Нэмж чадсангүй: ${err.message}`, 'error');
  } finally {
    btn.disabled = false;
  }
});

loadStudents();   // хуудас нээгдмэгц ажиллана
