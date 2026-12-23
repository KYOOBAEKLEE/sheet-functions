# 공개 페이지 5쪽 생성: python3 build.py (본문만 여기 두고 머리·꼬리는 공통)
import pathlib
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
    ("KR_HOLIDAYS(연도)", "공휴일목록", "날짜·이름 표", "그 해 공휴일 표, NETWORKDAYS 휴일 범위로도 사용"),
    ("BIZNO_CHECK(번호)", "사업자번호검사", "TRUE / FALSE", "사업자등록번호 검증 숫자 확인"),
    ("CHOSUNG(글자)", "초성", "ㅎㄱㄷ", "한글 초성만 뽑기"),
]
rows = "\n".join(f"<tr><td><code>={a}</code></td><td><code>={b}</code></td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in FUNCS)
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
<p>계산은 모두 구글 안에서 끝납니다. 시트 내용을 개발자나 외부 서버로 보내지 않고, 권한도 '지금 열린 시트'와 '안내창 표시' 두 가지만 씁니다.</p>
<h2>함수 목록</h2>
{TABLE}
<p><a href="guide.html">사용법 자세히 보기</a></p>
<h2>설치</h2>
<p>Google Workspace Marketplace 등록 심사 중입니다. 공개되면 이 자리에 설치 링크를 올립니다.</p>
<p>가계부·달력 서식이 필요하면 <a href="https://kyoobaeklee.github.io/free-templates/">무료 서식 모음</a>도 함께 써 보세요.</p>""")

page("guide.html", f"사용법 — {NAME}", f"{NAME} 함수별 사용법과 예시.",
     f"""<h1>사용법</h1>
<h2>시작하기</h2>
<ol><li>구글 시트에서 <b>확장 프로그램 → 부가기능 → 부가기능 설치하기</b>에서 '{NAME}'을 설치합니다.</li>
<li>셀에 <code>=KOR_AMOUNT(</code>처럼 함수를 입력합니다. 함수 이름을 치면 설명이 함께 뜹니다.</li>
<li><b>확장 프로그램 → {NAME} → 예시 시트 넣기</b>를 누르면 새 탭에 모든 함수 예시가 만들어집니다(기존 탭은 건드리지 않음).</li></ol>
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
<p>국세청 계산식으로 마지막 검증 숫자만 확인합니다. 실제 등록·휴업·폐업 여부는 확인하지 않습니다(국세청 홈택스에서 조회).</p>""")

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
<ul><li><b>지금 열린 스프레드시트</b>(<code>spreadsheets.currentonly</code>): 사용자가 메뉴에서 '예시 시트 넣기'를 누를 때 그 파일에 새 탭을 만들고 예시를 쓰는 데만 씁니다. 다른 파일이나 드라이브에는 접근하지 않습니다.</li>
<li><b>안내창 표시</b>(<code>script.container.ui</code>): 사용법 사이드바를 보여 주는 데만 씁니다.</li>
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
print("ok")
