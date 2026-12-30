# 공개 페이지 5쪽 생성: python3 build.py (본문만 여기 두고 머리·꼬리는 공통)
import datetime, html, pathlib, re
NAME = "한국 실무 함수"
EMAIL = "kyoobaek.lee@gmail.com"
UPDATED = "2026-12-23"
NAV = '<nav><a href="./">소개</a> · <a href="guide.html">사용법</a> · <a href="support.html">문의</a> · <a href="privacy.html">개인정보처리방침</a> · <a href="terms.html">이용약관</a></nav>'

def page(fname, title, desc, body):
    html = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<style>
body{{font-family:-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;max-width:760px;margin:0 auto;padding:24px 16px;line-height:1.7;color:#202124}}
h1{{font-size:26px;margin:8px 0}} h2{{font-size:19px;margin-top:32px}} nav{{font-size:14px;margin-bottom:16px}}
code{{background:#f1f3f4;padding:1px 5px;border-radius:4px}} table{{border-collapse:collapse;width:100%;font-size:14px}}
td,th{{border:1px solid #dadce0;padding:6px 8px;text-align:left;vertical-align:top}} th{{background:#f8f9fa}}
footer{{margin-top:48px;font-size:13px;color:#5f6368}} a{{color:#1a73e8}}
.meta{{font-size:13px;color:#5f6368}} .note{{background:#fef7e0;padding:8px 12px;border-radius:6px;font-size:14px}}
pre{{background:#f1f3f4;padding:12px;border-radius:6px;overflow-x:auto;font-size:13px;line-height:1.5}} pre code{{background:none;padding:0}}
</style></head><body>
{NAV}
{body}
<footer>{NAME} · 개발자 KYOOBAEK LEE · <a href="mailto:{EMAIL}">{EMAIL}</a></footer>
</body></html>
"""
    pathlib.Path(fname).write_text(html, encoding="utf-8")

FUNCS = [
    ("KOR_AMOUNT(금액)", "한글금액", "일백이십삼만사천오백", "엑셀 NUMBERSTRING과 같은 한글 금액"),
    ('KOR_AMOUNT(금액,"일금")', "한글금액", "일금 일백이십삼만사천오백원정", "견적서·영수증·계약서용"),
    ('KOR_AMOUNT(금액,"한자")', "한글금액", "壹百貳拾參萬肆阡伍百", "갖은자(위조 방지) 표기"),
    ('KOR_AMOUNT(금액,"읽기")', "한글금액", "백이십삼만 사천오백", "읽는 대로"),
    ("KOR_WON(금액)", "원단위", "1억 2,345만 6,789원", "억·만 단위로 끊어 쓰기"),
    ("KR_HOLIDAY(날짜)", "공휴일", "대체공휴일(설날)", "한국 공휴일 이름, 평일이면 빈칸"),
    ("KR_ISWORKDAY(날짜)", "영업일인가", "TRUE / FALSE", "주말·공휴일이 아니면 TRUE"),
    ("KR_NETWORKDAYS(시작,끝)", "영업일수", "246", "두 날짜 사이 영업일 수(양 끝 포함)"),
    ("KR_WORKDAY(시작,일수)", "영업일뒤", "2027-02-12", "영업일 N일 뒤 날짜(지급일·납기)"),
    ("KR_HOLIDAYS(연도)", "공휴일목록", "날짜·이름 표", "그 해 공휴일 표(2열). NETWORKDAYS 휴일 범위엔 CHOOSECOLS(…,1)로 날짜 열만"),
    ("BIZNO_CHECK(번호)", "사업자번호검사", "TRUE / FALSE", "사업자등록번호 검증 숫자 확인"),
    ("CHOSUNG(글자)", "초성", "ㅎㄱㄷ", "한글 초성만 뽑기"),
]
rows = "\n".join(f"<tr><td><code>={a}</code></td><td><code>={b}</code></td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in FUNCS)
ARTICLES = [
    ("korean-amount.html", "구글 시트에서 숫자를 한글 금액으로 바꾸기(NUMBERSTRING 대신)"),
    ("korean-workdays.html", "구글 시트에서 한국 공휴일을 뺀 영업일 계산하기(2027 공휴일 목록)"),
    ("bizno-check.html", "구글 시트에서 사업자등록번호가 맞는지 검사하기(복사용 수식)"),
]
ARTICLE_LINKS = "<h2>사용법 글</h2>\n<ul>" + "".join(f'<li><a href="{f}">{t}</a></li>' for f, t in ARTICLES) + "</ul>"
TABLE = f"<table><tr><th>함수</th><th>한글 이름</th><th>결과 예</th><th>쓰임</th></tr>\n{rows}\n</table>"

page("index.html", f"{NAME} — 구글 시트 한글 금액·한국 공휴일·영업일 함수",
     "구글 시트에 없는 한국 실무 함수: 한글 금액(NUMBERSTRING), 대체공휴일 포함 한국 영업일 계산, 사업자등록번호 검증, 초성.",
     f"""<h1>{NAME}</h1>
<p>구글 시트에는 엑셀의 <b>NUMBERSTRING</b>(한글 금액)이 없고, <b>NETWORKDAYS</b>는 한국 공휴일을 모릅니다. {NAME}은 이 빈자리를 채우는 구글 시트 부가기능입니다. 설치하면 셀에 바로 함수를 쓸 수 있습니다.</p>
<ul>
<li>한글 금액: <code>=KOR_AMOUNT(A2,"일금")</code> → 일금 일백이십삼만사천오백원정</li>
<li>한국 영업일: 설·추석·대체공휴일·임시공휴일·선거일(2025~2027, 노동절·제헌절 반영)을 빼고 계산</li>
<li>사업자등록번호 검증, 초성 추출, 억·만 단위 표기</li>
<li>모든 함수를 한글 이름으로도 씁니다: <code>=한글금액(A2)</code>, <code>=영업일수(A2,B2)</code></li>
</ul>
<h2>개인정보 걱정 없이</h2>
<p>계산은 모두 구글 안에서 끝납니다. 시트 내용을 개발자나 외부 서버로 보내지 않고, 권한도 '지금 열린 시트' 하나만 씁니다(구글 분류상 민감하지 않은 권한).</p>
<h2>함수 목록</h2>
{TABLE}
<p><a href="guide.html">사용법 자세히 보기</a></p>
{ARTICLE_LINKS}
<h2>설치</h2>
<p>Google Workspace Marketplace 등록 심사 중입니다. 공개되면 이 자리에 설치 링크를 올립니다.</p>
<p>가계부·달력 서식이 필요하면 <a href="https://kyoobaeklee.github.io/free-templates/">무료 서식 모음</a>도 함께 써 보세요.</p>""")

page("guide.html", f"사용법 — {NAME}", f"{NAME} 함수별 사용법과 예시.",
     f"""<h1>사용법</h1>
<h2>시작하기</h2>
<ol><li>구글 시트에서 <b>확장 프로그램 → 부가기능 → 부가기능 설치하기</b>에서 '{NAME}'을 설치합니다.</li>
<li>셀에 <code>=KOR_AMOUNT(</code>처럼 함수를 입력합니다. 함수 이름을 치면 설명이 함께 뜹니다.</li>
<li><b>확장 프로그램 → {NAME} → 예시·사용법 시트 넣기</b>를 누르면 새 탭에 모든 함수 예시가 만들어집니다(기존 탭은 건드리지 않음).</li></ol>
<p>칸 대신 범위(예: <code>=KOR_AMOUNT(A2:A100)</code>)를 넣으면 한 번에 계산됩니다.</p>
<h2>함수</h2>
{TABLE}
<h2>한글 금액 형식</h2>
<ul><li>생략: 엑셀 <code>NUMBERSTRING(금액,1)</code>과 같은 표기(일백이십삼만…)</li>
<li><code>"일금"</code>: 앞에 '일금', 뒤에 '원정'</li>
<li><code>"한자"</code>: 엑셀 <code>NUMBERSTRING(금액,2)</code>와 같은 갖은자</li>
<li><code>"읽기"</code>: 말하는 대로(백만, 만 천)</li></ul>
<p>소수점은 반올림합니다. "1,234,500원"처럼 쉼표·원이 붙은 글자도 읽습니다.</p>
<h2>공휴일 데이터</h2>
<p>관공서의 공휴일에 관한 규정(2026-04-30 개정, 노동절·제헌절 포함)과 우주항공청 월력요항 기준입니다. 지원 연도는 2025~2027년이고, 범위 밖 날짜는 틀린 값을 내는 대신 오류로 알려 줍니다. 임시공휴일이 새로 지정되면 업데이트합니다.</p>
<h2>사업자등록번호 검증</h2>
<p>국세청 계산식으로 마지막 검증 숫자만 확인합니다. 실제 등록·휴업·폐업 여부는 확인하지 않습니다(국세청 홈택스에서 조회).</p>
{ARTICLE_LINKS}""")

page("support.html", f"문의 — {NAME}", f"{NAME} 문의·오류 신고.",
     f"""<h1>문의·오류 신고</h1>
<p>사용 중 궁금한 점이나 오류는 메일로 보내 주세요. 영업일 기준 2일 안에 답합니다.</p>
<p>메일: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p>오류를 알려 주실 때는 ① 입력한 수식 ② 기대한 결과 ③ 실제 결과(오류 문구)를 적어 주시면 빨리 고칠 수 있습니다. 시트 파일 자체는 보내지 않으셔도 됩니다.</p>
<h2>자주 묻는 질문</h2>
<p><b>#ERROR!가 나와요.</b> 셀에 마우스를 올리면 이유가 보입니다. 공휴일 함수는 2025~2027년 밖의 날짜에 오류를 냅니다.</p>
<p><b>날짜 대신 숫자가 나와요.</b> KR_WORKDAY 결과 칸의 서식을 '날짜'로 바꿔 주세요(서식 → 숫자 → 날짜).</p>
<p><b>다른 파일에서 함수가 안 보여요.</b> 그 파일에서 확장 프로그램 → {NAME} 메뉴를 한 번 열면 함수가 켜집니다.</p>""")

page("privacy.html", f"개인정보처리방침 — {NAME}", f"{NAME} 개인정보처리방침.",
     f"""<h1>개인정보처리방침</h1>
<p>시행일: {UPDATED}</p>
<p>{NAME}(이하 '부가기능')은 구글 시트 부가기능입니다. 이 방침은 부가기능이 어떤 정보에 접근하고 어떻게 쓰는지 설명합니다.</p>
<h2>1. 접근하는 정보</h2>
<ul><li><b>지금 열린 스프레드시트</b>(<code>spreadsheets.currentonly</code>): 사용자가 메뉴에서 '예시·사용법 시트 넣기'를 누를 때 그 파일에 새 탭을 만들고 예시를 쓰는 데만 씁니다. 다른 파일이나 드라이브에는 접근하지 않습니다.</li>
<li>함수(<code>=KOR_AMOUNT</code> 등)는 셀에 입력된 값만 받아 계산하고 결과를 돌려줍니다.</li></ul>
<h2>2. 수집·저장·전송하지 않는 것</h2>
<p>부가기능은 이름, 이메일, 시트 내용 등 어떤 개인정보도 수집하거나 저장하지 않습니다. 모든 계산은 구글의 Apps Script 실행 환경 안에서 끝나며, 개발자 서버나 제3자에게 데이터를 보내지 않습니다. 광고·분석 도구도 쓰지 않습니다.</p>
<h2>3. 제3자 제공</h2>
<p>제공하지 않습니다. 판매·공유·광고 목적 이용도 하지 않습니다.</p>
<h2>4. Google API 데이터 사용</h2>
<p>{NAME}이 Google API에서 받은 정보의 사용과 다른 앱으로의 전송은 제한된 사용 요구사항을 포함한 <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API 서비스 사용자 데이터 정책</a>을 따릅니다.</p>
<p lang="en">The use and transfer of information received from Google APIs by {NAME} (Korea Work Functions) will adhere to the Google API Services User Data Policy, including the Limited Use requirements. The add-on does not collect, store or share any user data; all processing happens inside Google Apps Script.</p>
<h2>5. 권한 해제</h2>
<p>구글 계정 → 보안 → 타사 앱 액세스에서 언제든 권한을 해제할 수 있고, 시트의 확장 프로그램 → 부가기능 → 부가기능 관리에서 삭제할 수 있습니다.</p>
<h2>6. 문의</h2>
<p>개인정보 관련 문의: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<h2>7. 변경</h2>
<p>방침이 바뀌면 이 페이지에 시행일과 함께 알립니다.</p>""")

page("terms.html", f"이용약관 — {NAME}", f"{NAME} 이용약관.",
     f"""<h1>이용약관</h1>
<p>시행일: {UPDATED}</p>
<h2>1. 서비스</h2>
<p>{NAME}은 구글 시트에서 한글 금액 표기, 한국 공휴일·영업일 계산, 사업자등록번호 검증 숫자 확인, 초성 추출 함수를 제공하는 부가기능입니다. 현재 무료로 제공합니다.</p>
<h2>2. 결과의 정확성</h2>
<p>공휴일 데이터는 공개된 정부 고시를 바탕으로 하며, 임시공휴일 지정 등으로 실제와 달라질 수 있습니다. 급여·계약·법적 기한 등 중요한 계산은 공식 자료로 한 번 더 확인해 주세요. 사업자등록번호 검증은 검증 숫자만 확인하며 실제 등록 상태를 보증하지 않습니다.</p>
<h2>3. 책임의 한계</h2>
<p>부가기능은 '있는 그대로' 제공됩니다. 개발자는 고의나 중대한 과실이 없는 한 부가기능 사용으로 생긴 손해에 책임지지 않습니다.</p>
<h2>4. 금지 행위</h2>
<p>부가기능을 역설계해 재판매하거나, 구글 정책을 어기는 용도로 쓰지 않습니다.</p>
<h2>5. 변경·중단</h2>
<p>기능이나 약관이 바뀌면 이 페이지에 알립니다. 유료 기능을 추가하더라도 기존 무료 함수를 사전 안내 없이 유료로 바꾸지 않습니다.</p>
<h2>6. 문의</h2>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>""")
# ---------- Pro 안내·활성화 코드 받기 (2026-12-24) ----------
GUMROAD = "https://kyoobaek.gumroad.com/l/korean-sheet-pro"
ACTIVATE = "https://kwf-pro.netlify.app/.netlify/functions/activate"
page("pro.html", f"{NAME} Pro — 구글 시트 견적서·거래명세서·청구서 서식",
     "구글 시트에 견적서·거래명세서·청구서를 메뉴 한 번으로 넣는 Pro 기능. 합계 한글 금액(일금 ~원정), 세액 자동, 영업일 기한 계산. 9,900원 한 번 결제.",
     f"""<h1>{NAME} Pro</h1>
<p><b>구글 시트에 견적서·거래명세서·청구서를 메뉴 한 번으로 넣습니다.</b> 품목·수량·단가만 채우면 공급가액·세액·합계와 '일금 ~원정' 한글 금액이 자동으로 채워집니다.</p>
<p class="note">Pro 메뉴는 부가기능이 Google Workspace Marketplace에 공개된 뒤(2027년 1월 예정) 열립니다. 그 전에 구매하셨다면 공개될 때까지 기다리시거나 환불을 요청해 주세요.</p>
<p><img src="pro-quote.png" alt="견적서 넣기로 만든 견적서 탭: 합계금액 일금 삼십삼만원정, 공급가액·세액·합계 자동 계산" style="max-width:100%;border:1px solid #dadce0"></p>
<h2>들어 있는 것</h2>
<table><tr><th>메뉴</th><th>만들어지는 탭</th></tr>
<tr><td>견적서 넣기</td><td>견적일·유효기한(견적일부터 영업일 10일, 공휴일 제외)·수신·공급자 정보·품목 15줄</td></tr>
<tr><td>거래명세서 넣기</td><td>거래일·공급받는 자·품목 15줄·인수자 서명란</td></tr>
<tr><td>청구서 넣기</td><td>청구일·지급기한(영업일 7일)·입금 계좌·품목 15줄</td></tr></table>
<ul><li>세액은 공급가액 × 부가세율(기본 10%, 면세면 0%로 바꾸기)에서 원 미만을 버립니다.</li>
<li>공급자 사업자등록번호를 넣으면 옆 칸에 번호 형식이 맞는지 표시합니다.</li>
<li>늘 새 탭에 만들고, 이미 있는 탭은 건드리지 않습니다.</li></ul>
<h2>가격</h2>
<p><b>9,900원 한 번 결제</b>로 그 구글 계정의 모든 시트에서 씁니다. 무료 함수(한글 금액·공휴일·영업일 등)는 계속 무료입니다.</p>
<p><a href="{GUMROAD}" style="display:inline-block;background:#188038;color:#fff;padding:10px 18px;border-radius:6px;text-decoration:none">Gumroad에서 구매하기</a></p>
<h2>활성화 (구매 후 1분)</h2>
<ol><li>Gumroad 영수증 메일에 있는 <b>라이선스 키</b>를 아래 칸에 붙여 넣고 '코드 받기'를 누릅니다.</li>
<li>나온 <b>활성화 코드</b>(KWF1-로 시작)를 시트의 빈 칸 하나에 붙여 넣고 그 칸을 선택합니다.</li>
<li><b>확장 프로그램 → {NAME} → Pro 활성화</b>를 누릅니다. 코드가 든 칸은 지워지고 Pro가 켜집니다.</li></ol>
<p><input id="key" placeholder="XXXXXXXX-XXXXXXXX-XXXXXXXX-XXXXXXXX" style="width:100%;max-width:420px;padding:8px;font-size:15px" autocomplete="off" aria-label="Gumroad 라이선스 키"> <button id="go" style="padding:8px 14px;font-size:15px">코드 받기</button></p>
<p id="out" aria-live="polite"></p>
<script>
document.getElementById('go').onclick = async () => {{
  const b = document.getElementById('go'), out = document.getElementById('out');
  b.disabled = true; out.textContent = '확인 중…';
  try {{
    const r = await fetch('{ACTIVATE}', {{ method: 'POST', headers: {{ 'Content-Type': 'application/json' }}, body: JSON.stringify({{ key: document.getElementById('key').value }}) }});
    const d = await r.json();
    out.textContent = d.code ? '활성화 코드: ' : (d.error || '확인하지 못했습니다.');
    if (d.code) {{ const c = document.createElement('code'); c.style.cssText = 'font-size:17px;user-select:all'; c.textContent = d.code; out.appendChild(c); }}
  }} catch (e) {{ out.textContent = '서버에 연결하지 못했습니다. 잠시 뒤 다시 시도해 주세요.'; }}
  b.disabled = false;
}};
</script>
<p class="meta">코드 받기는 입력한 라이선스 키만 Gumroad 구매 확인에 쓰고 저장하지 않습니다. 활성화 코드는 부가기능 안에서 계산으로만 확인하며, 시트 내용은 어디에도 보내지 않습니다. 한 구매로 코드는 10번까지 받을 수 있습니다(다른 구글 계정에도 사용 가능).</p>
<h2>환불·문의</h2>
<p>구매 후 7일 안에 <a href="mailto:{EMAIL}">{EMAIL}</a>로 요청하면 전액 환불합니다. 서식에 넣고 싶은 항목이 있으면 같은 메일로 알려 주세요.</p>""")
# ---------- 사용법 글 3편 (2026-12-24, 수식은 실제 구글 시트에서 결과 확인) ----------
WRITTEN = "2026-12-24"
esc = html.escape
INSTALL_NOTE = '<p class="note">부가기능은 Google Workspace Marketplace 심사 중입니다. 공개되면 <a href="./">소개 쪽</a>에 설치 링크를 올립니다. 그전에는 이 글의 다른 방법을 쓰면 됩니다.</p>'
def related(cur):
    items = "".join(f'<li><a href="{f}">{t}</a></li>' for f, t in ARTICLES if f != cur)
    return f"<h2>함께 보면 좋은 글</h2>\n<ul>{items}<li><a href=\"guide.html\">{NAME} 함수 전체 사용법</a></li></ul>"

HOL = dict(re.findall(r"'(\d{4}-\d{2}-\d{2})': '([^']+)'", pathlib.Path("../addon/Holidays.js").read_text(encoding="utf-8")))
WD = "월화수목금토일"
def d_(k): return datetime.date.fromisoformat(k)
def workdays(a, b):
    n, d = 0, a
    while d <= b:
        if d.weekday() < 5 and d.isoformat() not in HOL: n += 1
        d += datetime.timedelta(1)
    return n

# 1) 한글 금액
SNIPPET = pathlib.Path("snippets/hangul-amount.js").read_text(encoding="utf-8")
AMT = [(1234500, "일백이십삼만사천오백", "壹百貳拾參萬肆阡伍百", "백이십삼만 사천오백"),
       (3300000, "삼백삼십만", "參百參拾萬", "삼백삼십만"),
       (15000, "일만오천", "壹萬伍阡", "만 오천"),
       (110000, "일십일만", "壹拾壹萬", "십일만"),
       (250000000, "이억오천만", "貳億伍阡萬", "이억 오천만")]
amt_rows = "\n".join(f"<tr><td>{n:,}</td><td>{a}</td><td>일금 {a}원정</td><td>{h}</td><td>{r}</td></tr>" for n, a, h, r in AMT)
F_AMT_RECEIPT = '=한글금액(D10,"일금")&" (₩"&TEXT(D10,"#,##0")&")"'
page("korean-amount.html", "구글 시트 한글 금액 변환 — NUMBERSTRING 대신 '일금 ~원정' 넣는 법",
     "구글 시트에는 엑셀 NUMBERSTRING 함수가 없습니다. 견적서·영수증에 '일금 일백이십삼만사천오백원정'을 넣는 두 가지 방법(부가기능, 붙여 넣는 Apps Script 코드)과 한자 갖은자 표기.",
     f"""<h1>구글 시트에서 숫자를 한글 금액으로 바꾸기</h1>
<p class="meta">{WRITTEN} 작성 · 수식은 구글 시트에서 직접 확인</p>
<p><b>요약:</b> 구글 시트에는 엑셀의 <code>NUMBERSTRING</code> 함수가 없습니다. <code>=NUMBERSTRING(1234500,1)</code>을 넣으면 <code>#NAME?</code> 오류가 나고, 엑셀 숫자 서식 코드 <code>[DBNum1]</code>을 TEXT 함수에 넣어도 빈칸이 나옵니다. 대신 ① 부가기능 '{NAME}'의 <code>=한글금액()</code>을 쓰거나 ② 아래 코드를 Apps Script에 붙여 넣으면 엑셀과 같은 표기를 얻습니다.</p>
<h2>결과 미리 보기</h2>
<table><tr><th>금액</th><th>기본</th><th>"일금"</th><th>"한자"(갖은자)</th><th>"읽기"</th></tr>
{amt_rows}
</table>
<p>기본 형식은 엑셀 <code>NUMBERSTRING(금액,1)</code>, "한자"는 <code>NUMBERSTRING(금액,2)</code>와 같은 표기입니다. 기본 형식은 '일십일만'처럼 숫자 1도 빠짐없이 '일'로 씁니다. 말할 때처럼 '십일만'으로 쓰려면 "읽기" 형식을 고릅니다.</p>

<h2>방법 1. 부가기능: 설치 한 번으로 모든 파일에서</h2>
{INSTALL_NOTE}
<ul><li><code>=한글금액(D10)</code> 또는 <code>=KOR_AMOUNT(D10)</code>: 일백이십삼만사천오백</li>
<li><code>=한글금액(D10,"일금")</code>: 일금 일백이십삼만사천오백원정</li>
<li><code>=한글금액(D10,"한자")</code>, <code>=한글금액(D10,"읽기")</code>: 갖은자, 읽는 대로</li>
<li><code>=원단위(D10)</code>: 1억 2,345만 6,789원처럼 억·만 단위로 끊어 쓰기</li>
<li><code>=한글금액(D2:D100)</code>처럼 범위를 넣으면 한 번에 계산합니다.</li></ul>
<p>계산은 구글 안에서 끝나고 시트 내용을 밖으로 보내지 않습니다. 권한은 '지금 열린 시트' 하나만 씁니다.</p>

<h2>방법 2. 지금 바로: Apps Script에 코드 붙여 넣기</h2>
<ol><li>구글 시트에서 <b>확장 프로그램 → Apps Script</b>를 엽니다.</li>
<li>편집기에 <code>function myFunction() {{}}</code>만 있으면 지우고 아래 코드를 붙여 넣습니다. 이미 다른 코드가 있으면 맨 아래에 이어 붙입니다.</li>
<li>저장(Ctrl+S, 맥은 ⌘+S)하고 시트로 돌아옵니다.</li>
<li>셀에 <code>=한글금액(A2)</code> 또는 <code>=한글금액(A2,"일금")</code>을 입력합니다.</li></ol>
<pre><code>{esc(SNIPPET)}</code></pre>
<ul><li>계산만 하는 함수라 권한 승인 창이 뜨지 않습니다.</li>
<li>이 코드는 붙여 넣은 파일에서만 동작합니다. 다른 파일에서도 쓰려면 그 파일에 다시 붙여 넣습니다.</li>
<li>기본·"일금" 두 형식만 들어 있습니다(한자·읽기 형식은 부가기능). 숫자 2,000여 개로 부가기능과 결과가 같은지 대조했습니다.</li></ul>

<h2>견적서·영수증에 넣는 예</h2>
<p>D10 칸에 합계(<code>=SUM(D2:D9)</code>)가 있다면 합계금액 칸에 이렇게 씁니다.</p>
<pre><code>{esc(F_AMT_RECEIPT)}</code></pre>
<p>결과: <b>일금 삼백삼십만원정 (₩3,300,000)</b>. 품목 금액을 고치면 한글 금액도 바로 다시 계산됩니다.</p>

<h2>표기 규칙</h2>
<ul><li><b>일금 ~원정</b>: 금액 앞뒤를 막아 다른 글자를 끼워 넣지 못하게 쓰는 관례입니다.</li>
<li><b>갖은자(壹·貳·參)</b>: 획을 더해 숫자를 고치기 어렵게 만든 한자입니다. 계약서·차용증에 씁니다.</li>
<li>소수점은 반올림하고, 음수는 '마이너스'를 붙입니다. "1,234,500원"처럼 쉼표·원이 붙은 글자도 읽습니다.</li></ul>

<h2>자주 묻는 질문</h2>
<p><b>엑셀 파일을 구글 시트로 열었더니 한글 금액 칸이 #NAME?이에요.</b> 구글 시트에 NUMBERSTRING이 없어서입니다. 그 칸을 <code>=한글금액(금액칸)</code>으로 바꿔 넣으면 됩니다.</p>
<p><b>조 단위도 되나요?</b> 됩니다. 9천조(약 9,007조)까지 정확히 계산합니다.</p>
{related("korean-amount.html")}
<p>견적·마진 계산 서식이 필요하면 <a href="https://kyoobaeklee.github.io/free-templates/guide/margin-profit-excel.html">마진·이익 계산 엑셀(무료)</a>, 구글 시트 가계부는 <a href="https://kyoobaeklee.github.io/free-templates/guide/google-sheets-budget.html">구글 시트 가계부 사용법</a>을 참고하세요.</p>""")

# 2) 한국 영업일
H27 = sorted(k for k in HOL if k.startswith("2027"))
H_ALL = sorted(k for k in HOL if k[:4] in ("2026", "2027"))
mrows, tot = [], 0
for m in range(1, 13):
    a = datetime.date(2027, m, 1); b = (datetime.date(2027, m + 1, 1) if m < 12 else datetime.date(2028, 1, 1)) - datetime.timedelta(1)
    wk = sum(1 for i in range((b - a).days + 1) if (a + datetime.timedelta(i)).weekday() < 5)
    n = workdays(a, b); tot += n
    off = ", ".join(f"{d_(k).day}일" for k in H27 if d_(k).month == m and d_(k).weekday() < 5)
    mrows.append(f"<tr><td>{m}월</td><td>{wk}</td><td>{wk - n}{(' (' + off + ')') if off else ''}</td><td><b>{n}</b></td></tr>")
assert tot == 246 and workdays(datetime.date(2026, 1, 1), datetime.date(2026, 12, 31)) == 245
hrows = "\n".join(f"<tr><td>{k}</td><td>{WD[d_(k).weekday()]}</td><td>{HOL[k]}</td></tr>" for k in H27)
F_WD = [("=NETWORKDAYS(A2,B2,공휴일!A:A)", "A2~B2 사이 영업일 수(양 끝 포함)"),
        ("=WORKDAY(A2,3,공휴일!A:A)", "A2에서 3영업일 뒤 날짜(결과 칸 서식은 날짜)"),
        ("=WORKDAY(A2,-1,공휴일!A:A)", "A2 바로 전 영업일"),
        ("=NETWORKDAYS.INTL(A2,B2,11,공휴일!A:A)", "일요일만 쉬는 곳(토요일 근무)의 근무일 수"),
        ("=COUNTIF(공휴일!A:A,A2)>0", "A2가 공휴일이면 TRUE")]
f_wd = "\n".join(f"<tr><td><code>{esc(f)}</code></td><td>{t}</td></tr>" for f, t in F_WD)
F_PRACT = [("=WORKDAY(A2,30,공휴일!A:A)", "계약일 A2로부터 30영업일 뒤 납기"),
           ("=WORKDAY(EOMONTH(A2,0)+1,-1,공휴일!A:A)", "그달 말일이 휴일이면 그 전 영업일(월말 지급일)"),
           ("=NETWORKDAYS(TODAY(),EOMONTH(TODAY(),0),공휴일!A:A)", "이번 달 남은 영업일(오늘 포함)")]
f_pr = "\n".join(f"<tr><td><code>{esc(f)}</code></td><td>{t}</td></tr>" for f, t in F_PRACT)
page("korean-workdays.html", "구글 시트 영업일 계산 — 한국 공휴일 빼는 NETWORKDAYS·WORKDAY (2027 공휴일 목록)",
     "구글 시트 NETWORKDAYS·WORKDAY에 2026·2027 한국 공휴일(대체공휴일·노동절·제헌절 포함)을 넣어 영업일 수와 N영업일 뒤 날짜를 계산하는 법. 복사용 공휴일 목록, 2027년 월별 영업일 수.",
     f"""<h1>구글 시트에서 한국 공휴일을 뺀 영업일 계산하기</h1>
<p class="meta">{WRITTEN} 작성 · 수식은 구글 시트에서 직접 확인</p>
<p><b>요약:</b> 구글 시트의 <code>NETWORKDAYS</code>·<code>WORKDAY</code>는 토·일만 뺍니다. 설·추석·대체공휴일까지 빼려면 세 번째 칸에 공휴일 날짜 목록을 넣어야 합니다. 아래 목록을 '공휴일' 탭 A열에 붙여 넣고 <code>=NETWORKDAYS(A2,B2,공휴일!A:A)</code>를 쓰면 됩니다. 2027년 영업일은 <b>246일</b>, 2026년은 245일입니다.</p>

<h2>2027년 월별 영업일 수</h2>
<table><tr><th>월</th><th>평일(월~금)</th><th>평일에 낀 공휴일</th><th>영업일</th></tr>
{"".join(mrows)}
<tr><td>합계</td><td></td><td></td><td><b>{tot}</b></td></tr></table>

<h2>방법 1. 함수만으로: 공휴일 목록 붙여 넣기</h2>
<ol><li>시트 아래 <b>+</b>로 새 탭을 만들고 이름을 <code>공휴일</code>로 바꿉니다.</li>
<li>그 탭의 <b>A1 칸</b>에 아래 날짜 목록을 붙여 넣습니다. 날짜로 자동 인식됩니다.</li>
<li>계산할 탭에서 아래 수식을 씁니다.</li></ol>
<p><b>주의:</b> 공휴일 열(A열)에는 날짜만 둡니다. 같은 열에 '공휴일' 같은 제목이나 이름 글자가 하나라도 있으면 <code>#VALUE!</code> 오류가 납니다(구글 시트에서 확인). 공휴일 이름을 적고 싶으면 B열에 적습니다.</p>
<p>2026·2027년 공휴일({len(H_ALL)}개, 복사용):</p>
<pre><code>{chr(10).join(H_ALL)}</code></pre>
<table><tr><th>수식</th><th>결과</th></tr>
{f_wd}
</table>
<p>예: 2027-02-01~2027-02-28은 <b>18</b>영업일(평일 20일 중 설 연휴 8·9일 제외), <code>=WORKDAY(DATE(2027,2,5),3,공휴일!A:A)</code>는 <b>2027-02-12</b>입니다. 회사 창립기념일처럼 따로 쉬는 날은 A열 아래에 날짜를 더 적으면 함께 빠집니다.</p>

<h2>2027년 공휴일 목록</h2>
<table><tr><th>날짜</th><th>요일</th><th>이름</th></tr>
{hrows}
</table>
<p>관공서의 공휴일에 관한 규정(2026-04-30 개정: 노동절·제헌절 공휴일)과 우주항공청 월력요항 기준입니다. 2027년은 대체공휴일이 7일(설날·노동절·제헌절·광복절·개천절·한글날·기독탄신일)이라 영업일 계산에서 빠뜨리기 쉽습니다. 임시공휴일이 새로 지정되면 목록에 한 줄 더하면 됩니다.</p>

<h2>방법 2. 부가기능: 목록 없이 바로</h2>
{INSTALL_NOTE}
<table><tr><th>수식</th><th>결과</th></tr>
<tr><td><code>=영업일수(A2,B2)</code> · <code>=KR_NETWORKDAYS(A2,B2)</code></td><td>영업일 수</td></tr>
<tr><td><code>=영업일뒤(A2,3)</code> · <code>=KR_WORKDAY(A2,3)</code></td><td>3영업일 뒤 날짜</td></tr>
<tr><td><code>=공휴일(A2)</code> · <code>=KR_HOLIDAY(A2)</code></td><td>"대체공휴일(설날)"처럼 이름, 평일이면 빈칸</td></tr>
<tr><td><code>=영업일인가(A2)</code> · <code>=KR_ISWORKDAY(A2)</code></td><td>TRUE / FALSE</td></tr>
<tr><td><code>=공휴일목록(2027)</code> · <code>=KR_HOLIDAYS(2027)</code></td><td>그 해 공휴일 표(날짜·이름)</td></tr>
</table>
<p>기본 NETWORKDAYS에 공휴일 표를 넘길 때는 날짜 열만 고릅니다: <code>=NETWORKDAYS(A2,B2,CHOOSECOLS(KR_HOLIDAYS(2027),1))</code>. 지원 연도는 2025~2027년이고, 범위 밖 날짜는 틀린 값 대신 오류로 알려 줍니다.</p>

<h2>실무에서 자주 쓰는 수식</h2>
<table><tr><th>수식</th><th>쓰임</th></tr>
{f_pr}
</table>

<h2>자주 묻는 질문</h2>
<p><b>결과가 46430 같은 숫자로 나와요.</b> WORKDAY 결과 칸을 고르고 서식 → 숫자 → 날짜로 바꿉니다.</p>
<p><b>시작일도 세나요?</b> NETWORKDAYS는 시작일과 종료일이 영업일이면 둘 다 셉니다. '다음 날부터' 세려면 시작일에 1을 더합니다.</p>
<p><b>토요일 공휴일은요?</b> 토·일은 원래 빠지므로 목록에 있어도 결과가 같습니다. 대체공휴일이 생기면 그 월요일이 목록에 들어 있습니다.</p>
{related("korean-workdays.html")}
<p>시트 없이 바로 계산하려면 <a href="https://kyoobaeklee.github.io/date-calc/">날짜 계산기(영업일·D-day)</a>를, 2027 달력이 필요하면 <a href="https://kyoobaeklee.github.io/free-templates/guide/calendar-2027-excel.html">2027 달력 엑셀(무료)</a>과 <a href="https://kyoobaeklee.github.io/free-templates/guide/annual-leave-2027.html">2027 연차 관리표</a>를 쓰세요.</p>""")

# 3) 사업자등록번호 검증
F_BIZ = '=LET(s,REGEXREPLACE(A2&"","[^0-9]",""),IF(LEN(s)<>10,FALSE,LET(d,ARRAYFORMULA(VALUE(MID(s,SEQUENCE(1,10),1))),MOD(10-MOD(SUMPRODUCT(d,{1,3,7,1,3,7,1,3,5,0})+INT(INDEX(d,1,9)*5/10),10),10)=INDEX(d,1,10))))'
F_BIZ_BLANK = '=IF(A2="","",' + F_BIZ[1:] + ')'
W = [1, 3, 7, 1, 3, 7, 1, 3, 5]
EX = "1248100998"
prods = [int(EX[i]) * W[i] for i in range(9)]
s9 = sum(prods); extra = int(EX[8]) * 5 // 10; chk = (10 - (s9 + extra) % 10) % 10
assert chk == int(EX[9])
wrow = "".join(f"<td>{EX[i]}×{W[i]}={prods[i]}</td>" for i in range(9))
page("bizno-check.html", "구글 시트 사업자등록번호 검증 수식(복사용)과 검증 원리",
     "거래처 사업자등록번호 10자리가 맞게 적혔는지 구글 시트에서 한 번에 확인하는 수식. 하이픈이 있어도 되고, 검증 숫자 계산 원리와 한계(휴·폐업은 홈택스 조회)까지 정리했습니다.",
     f"""<h1>구글 시트에서 사업자등록번호가 맞는지 검사하기</h1>
<p class="meta">{WRITTEN} 작성 · 수식은 구글 시트에서 직접 확인</p>
<p><b>요약:</b> 사업자등록번호 10자리의 마지막 숫자는 앞 9자리로 계산하는 '검증 숫자'입니다. 아래 수식을 B2에 넣고 아래로 채우면 잘못 옮겨 적은 번호가 FALSE로 나옵니다. 숫자 한 자리를 잘못 쓴 경우는 항상 잡아내고, 이웃한 두 숫자를 바꿔 쓴 경우는 약 89%를 잡아냅니다(무작위 번호 2만 개로 계산). 다만 실제로 등록된 사업자인지, 휴·폐업했는지는 알 수 없습니다.</p>

<h2>복사해서 쓰는 수식</h2>
<p>A2에 번호가 있을 때 B2에 붙여 넣습니다.</p>
<pre><code>{esc(F_BIZ)}</code></pre>
<p>빈칸은 비워 두고 싶으면 이렇게 감쌉니다.</p>
<pre><code>{esc(F_BIZ_BLANK)}</code></pre>
<table><tr><th>A열 입력</th><th>결과</th><th>설명</th></tr>
<tr><td>124-81-00998</td><td>TRUE</td><td>하이픈이 있어도 됩니다</td></tr>
<tr><td>124-81-00999</td><td>FALSE</td><td>마지막 숫자가 틀림</td></tr>
<tr><td>1248100998</td><td>TRUE</td><td>숫자로 입력돼 있어도 됩니다</td></tr>
<tr><td>123-45-6789</td><td>FALSE</td><td>9자리라 10자리가 아님</td></tr></table>
<p>틀린 번호만 보려면 <b>데이터 → 필터 만들기</b>를 켜고 B열에서 FALSE만 고릅니다.</p>

<h2>검증 숫자 계산 원리</h2>
<ol><li>앞 9자리에 차례로 <b>1, 3, 7, 1, 3, 7, 1, 3, 5</b>를 곱해 더합니다.</li>
<li>9번째 숫자 × 5의 십의 자리(9번째×5÷10의 몫)를 한 번 더 더합니다.</li>
<li>10에서 합의 일의 자리를 뺍니다(10이 되면 0). 이 값이 10번째 숫자와 같으면 맞는 번호입니다.</li></ol>
<p>예: 124-81-00998</p>
<table><tr>{wrow}</tr></table>
<p>곱의 합 {s9} + ({EX[8]}×5÷10의 몫) {extra} = {s9 + extra} → 10 − {(s9 + extra) % 10} = <b>{chk}</b> = 마지막 숫자 {EX[9]}. 맞는 번호입니다.</p>
<p>번호는 3-2-5 자리로 나뉩니다. 앞 3자리는 처음 등록한 세무서, 가운데 2자리는 개인·법인 같은 사업자 구분, 뒤 5자리는 일련번호 4자리와 검증 숫자 1자리입니다. 13자리 법인등록번호는 다른 번호이고 검증 방식도 다릅니다.</p>

<h2>부가기능으로 더 짧게</h2>
{INSTALL_NOTE}
<p><code>=사업자번호검사(A2)</code> 또는 <code>=BIZNO_CHECK(A2)</code>. <code>=BIZNO_CHECK(A2:A500)</code>처럼 범위를 넣으면 한 번에 검사합니다. 계산은 구글 안에서 끝나고 번호를 밖으로 보내지 않습니다.</p>

<h2>실제 상태는 따로 확인</h2>
<p>검증 숫자가 맞아도 발급된 적 없는 번호일 수 있고, 휴업·폐업 여부도 알 수 없습니다. 세금계산서를 끊거나 거래를 시작하기 전에는 국세청 <a href="https://www.hometax.go.kr/">홈택스</a>의 사업자 상태 조회로 확인하세요. 번호가 많으면 공공데이터포털의 국세청 사업자등록 상태조회 API를 쓸 수 있습니다.</p>
{related("bizno-check.html")}
<p>거래처·재고를 시트로 관리한다면 <a href="https://kyoobaeklee.github.io/free-templates/guide/inventory-excel.html">재고관리 엑셀(무료)</a>도 참고하세요.</p>""")
print("ok")

# 사이트맵: 공개 쪽 전부(구글 확인 파일 제외) — 색인 발견용
_urls = sorted(p.name for p in pathlib.Path(".").glob("*.html") if not p.name.startswith("google"))
pathlib.Path("sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join("<url><loc>https://kyoobaeklee.github.io/sheet-functions/%s</loc></url>\n" % ("" if n == "index.html" else n) for n in _urls) + "</urlset>\n", encoding="utf-8")
