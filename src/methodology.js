import csv from '../zh-in-ua.csv?raw';
import { pinyinToIPA } from './app/ipa.js';

const body = document.querySelector('#full-transcription-body');
const summary = document.querySelector('#table-summary');

function parseRows(source) {
  return source.replace(/^\\uFEFF/u, '').trim().split(/\\r?\\n/u).slice(1).map((line) => {
    const [number, pinyin, kirnosova, kirnosovaTsisar, nanu] = line.split(';');
    return { number, pinyin, kirnosova, kirnosovaTsisar, nanu };
  });
}
function cell(value) {
  const td = document.createElement('td');
  td.textContent = value === '' || value == null ? '—' : value;
  return td;
}
const rows = parseRows(csv);
const fragment = document.createDocumentFragment();
for (const row of rows) {
  const tr = document.createElement('tr');
  tr.append(cell(row.number), cell(row.pinyin), cell(pinyinToIPA(row.pinyin) || '—'),
    cell(row.kirnosova), cell(row.kirnosovaTsisar), cell(row.nanu));
  fragment.append(tr);
}
body.replaceChildren(fragment);
const blanks = rows.reduce((n, row) => n + [row.kirnosova, row.kirnosovaTsisar, row.nanu].filter(v => v === '').length, 0);
summary.textContent = `У таблиці ${rows.length} рядків; відображено всі ключі Pinyin. Порожніх клітинок українських відповідників: ${blanks}. IPA подано за актуальним резолвером проєкту без тонового контуру.`;
