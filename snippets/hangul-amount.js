/**
 * 숫자를 한글 금액으로 바꿉니다. 예: =한글금액(A2) → 일백이십삼만사천오백, =한글금액(A2,"일금") → 일금 …원정
 * @param {number} amount 금액(칸이나 범위)
 * @param {string} style 생략 또는 "일금"
 * @return 한글 금액
 * @customfunction
 */
function 한글금액(amount, style) {
  if (Array.isArray(amount)) return amount.map(function (row) { return row.map(function (v) { return 한글금액(v, style); }); });
  if (amount === '' || amount === null) return '';
  var n = Math.round(Number(String(amount).replace(/[,\s원₩]/g, '')));
  if (!isFinite(n)) throw new Error('숫자가 아닙니다: ' + amount);
  var digit = ['', '일', '이', '삼', '사', '오', '육', '칠', '팔', '구'], small = ['', '십', '백', '천'], big = ['', '만', '억', '조'];
  var s = String(Math.abs(n)), out = '';
  for (var g = 0; s.length; g++) {
    var four = s.slice(-4), part = '';
    s = s.slice(0, -4);
    for (var i = 0; i < four.length; i++) {
      var d = +four[four.length - 1 - i];
      if (d) part = digit[d] + small[i] + part;
    }
    if (part) out = part + big[g] + out;
  }
  out = (n < 0 ? '마이너스 ' : '') + (out || '영');
  return style === '일금' ? '일금 ' + out + '원정' : out;
}
