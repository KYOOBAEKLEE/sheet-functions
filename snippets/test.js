// 자체검사: node snippets/test.js — 글에 싣는 붙여넣기 코드가 부가기능 KOR_AMOUNT와 같은 값을 내는지 확인
const fs = require('fs'), vm = require('vm'), A = require('assert');
const add = { Utilities: {}, SpreadsheetApp: {} }, snip = {};
vm.createContext(add); vm.createContext(snip);
for (const f of ['Holidays.js', 'Code.js']) vm.runInContext(fs.readFileSync(__dirname + '/../../addon/' + f, 'utf8'), add);
vm.runInContext(fs.readFileSync(__dirname + '/hangul-amount.js', 'utf8'), snip);
const nums = [0, 1, 7, 10, 11, 100, 1000, 10000, 10001, 15000, 110000, 1010000, 1234500, 3300000, 50000000, 100010001, 250000000, -5000, 999999999999, 1e15];
for (let i = 0; i < 2000; i++) nums.push(Math.floor(Math.random() * 10 ** (1 + Math.floor(Math.random() * 15))));
for (const n of nums) {
  A.strictEqual(snip.한글금액(n), add.KOR_AMOUNT(n), String(n));
  A.strictEqual(snip.한글금액(n, '일금'), add.KOR_AMOUNT(n, '일금'), String(n));
}
A.strictEqual(snip.한글금액('1,234,500원'), '일백이십삼만사천오백');
A.strictEqual(snip.한글금액(''), '');
A.deepStrictEqual(JSON.parse(JSON.stringify(snip.한글금액([[1], [20]]))), [['일'], ['이십']]);
A.throws(() => snip.한글금액('abc'));
console.log('ok', nums.length);
