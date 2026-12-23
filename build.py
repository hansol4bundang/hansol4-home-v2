#!/usr/bin/env python3
# 한솔 4단지 홈페이지 v2 생성: 기존 hansol4-home/index.html의 내용·스크립트는 유지하고
# 디자인(CSS)과 일부 마크업만 금호현대 스타일(플랫·각진 박스·큰 풀블리드 히어로)로 교체한다.
import re, shutil, os

SRC = "/Users/user/Desktop/Claude_j/hansol4-home/index.html"
OUT_DIR = "/Users/user/Desktop/Claude_j/hansol4-home-v2"
s = open(SRC, encoding="utf-8").read()
css = open(os.path.join(OUT_DIR, "style.css"), encoding="utf-8").read()

# 1) 폰트: Noto Sans KR → Pretendard, 기존 <style> 전체 교체
s = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\s*<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\s*<link rel="stylesheet" href="https://fonts.googleapis.com/[^>]*>',
           '<link rel="preconnect" href="https://cdn.jsdelivr.net">\n<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">', s, count=1)
s = re.sub(r"<style>.*?</style>", lambda m: "<style>\n" + css + "\n</style>", s, count=1, flags=re.S)
s = s.replace('content="#FFFFFF"', 'content="#075946"', 1)

# 2) 헤더: 히어로 위에서는 투명(over), 로고 옆 보조 문구
s = s.replace('<header class="header" id="header">', '<header class="header over" id="header">', 1)
s = s.replace('<span class="brand-tx">한솔마을 <span>4단지</span></span>',
              '<span class="brand-tx"><b>한솔마을 4단지</b><small>주민대표단</small></span>', 1)

# 3) 히어로: 영문 아이브로우 + 버튼 2개 + 스크롤 표시
s = s.replace('<p class="lead">우리 단지 재건축의 모든 과정과 필요한 정보를 한눈에 보실 수 있습니다.</p>',
              '<p class="lead">우리 단지 재건축의 모든 과정과 필요한 정보를 한눈에 보실 수 있습니다.</p>\n'
              '      <div class="h-cta"><a class="x-btn white" href="#progress">진행 순서 보기</a></div>', 1)

# 2-1) 진행 순서 라벨의 강제 줄바꿈을 공백으로(리스트형에서 글자가 붙지 않도록)
s = re.sub(r'<ol class="pg">.*?</ol>', lambda m: re.sub(r'\s*<br>\s*', ' ', m.group(0)), s, count=1, flags=re.S)

# 번호를 01~10 두 자리로 통일(정렬)
s = re.sub(r'<span class="dot">(\d+)</span>', lambda m: '<span class="dot">%02d</span>' % int(m.group(1)), s)

for a, b in [("특별정비 구역", "특별정비구역"), ("사업시행 계획", "사업시행계획"), ("관리처분 계획", "관리처분계획"), ("재건축추진 준비위원회", "재건축추진준비위원회")]:
    s = s.replace('class="lb">' + a, 'class="lb">' + b)

s = s.replace('<span class="hero-note">', '<div class="h-scroll" aria-hidden="true">SCROLL<i></i></div>\n      <span class="hero-note">', 1)

# 진행 경과 제목 앞 ✓ / → 아이콘 제거
s = re.sub(r'<span class="tl-ic" aria-hidden="true">[^<]*</span>', '', s)

# 네이버 카페·카카오톡 순서: ①②③ 대신 진행 순서와 같은 큰 숫자(01, 02 …)
cm = {"①": "01", "②": "02", "③": "03", "④": "04"}
_i = s.index('<section class="sec" id="contact">')
_head, _tail = s[:_i], s[_i:]
_tail = re.sub(r'<b>([①②③④]) ', lambda m: '<b><i class="n">%s</i>' % cm[m.group(1)], _tail)
_tail = _tail.replace('<li class="last"><div class="fs"><b>카페 이용</b>', '<li class="last"><div class="fs"><b><i class="n">03</i>카페 이용</b>', 1)
s = _head + _tail

# 사업방식 선호도 조사 결과: 레퍼런스처럼 3칸(라벨·큰 숫자·가는 진행 선·순위)
_new = '''<div class="mres1">
          <div class="bar" role="img" aria-label="신탁 69%, 조합 28%, 공공 3%"><i style="flex:69"></i><i style="flex:28"></i><i style="flex:3"></i></div>
          <p class="vals"><span><u></u>신탁 <b>69%</b></span><span><u></u>조합 <b>28%</b></span><span><u></u>공공 <b>3%</b></span></p>
        </div>'''
s = re.sub(r'<div class="mres-bar".*?</ul>', lambda m: _new, s, count=1, flags=re.S)

# 사업 개요 섹션: 히어로 바로 아래(진행 순서 앞). 기존 소제목 번호는 1씩 뒤로 민다.
s = re.sub(r'<div class="tagline">(\d+)\. ', lambda m: '<div class="tagline">%d. ' % (int(m.group(1)) + 1), s)
_ov = '''<section class="sec ov" id="overview" aria-label="사업 개요">
    <div class="wrap">
      <div class="sec-head">
        <div class="tagline">1. 사업 개요</div>
        <h2>한솔마을 4단지 재건축, 이런 계획입니다</h2>
        <p>1,651세대 단지를 2,396세대, 최고 38층으로 재건축하는 계획안입니다.</p>
      </div>
      <div class="ov4">
        <div><span class="l">계획 세대수</span><b>2,396세대</b><span class="s">현재 1,651세대</span></div>
        <div><span class="l">최고 층수</span><b>38층</b><span class="s">현재 25층</span></div>
        <div><span class="l">조합원 분양</span><b>1,651세대</b><span class="s">기존 세대 기준</span></div>
        <div><span class="l">일반 분양</span><b>745세대</b><span class="s">계획 세대수 − 조합원 분양</span></div>
      </div>
      <dl class="ovt">
        <div><dt>위치</dt><dd>경기도 성남시 분당구 정자동 한솔마을 4단지</dd></div>
        <div><dt>추진 방식</dt><dd>4단지 단독 재건축 (노후계획도시특별법)</dd></div>
        <div><dt>추진 주체</dt><dd>주민대표단</dd></div>
        <div><dt>현재 목표</dt><dd>특별정비구역 3차 선정</dd></div>
      </dl>
      <p class="ov-note">※ 계획 수치는 2026년 5월 기준 주민 공람 자료이며, 특별정비구역 지정과 인허가 과정에서 바뀔 수 있습니다.</p>
    </div>
  </section>

  '''
s = s.replace('<section class="progress"', _ov + '<section class="progress"', 1)
s = s.replace('<a href="#progress">진행 순서</a>', '<a href="#overview">사업 개요</a>\n      <a href="#progress">진행 순서</a>', 1)

# 3-1) 이미지 없는 텍스트형 히어로: 배경 이미지·예시 이미지 문구 제거
s = re.sub(r'<img class="hero-bg"[^>]*>', '<img class="hero-bg" src="hero-city.jpg" width="1584" height="672" alt="밤에 본 미래 도시 모습의 예시 이미지">', s, count=1)

s = s.replace("  // 상단 메뉴: 스크롤 위치에 맞는 항목 강조",
"""  // 히어로 위에서는 헤더를 투명하게, 지나가면 흰 배경으로
  var heroEl = document.querySelector(".hero");
  function over() {
    var on = window.scrollY < heroEl.offsetHeight - header.offsetHeight - 10;
    header.classList.toggle("over", on && !header.classList.contains("open"));
  }
  window.addEventListener("scroll", over, { passive: true });
  window.addEventListener("resize", over);
  burger.addEventListener("click", over);
  over();

  // 상단 메뉴: 스크롤 위치에 맞는 항목 강조""", 1)

s = s.replace('hansol4bundang.github.io/hansol4-home/', 'hansol4bundang.github.io/hansol4-home-v2/')

# 홈페이지 TF 요청(2026-12-23) 반영
# 동의서 섹션은 확인이 필요해 우선 삭제하고, 뒤 소제목 번호를 당긴다.
s, n = re.subn(r'<section class="sec" id="consent">.*?</section>\s*', '', s, count=1, flags=re.S)
assert n == 1, "동의서 섹션 없음"
s, n = re.subn(r'\s*<a href="#consent">[^<]*</a>', '', s)
assert n >= 1, "동의서 메뉴 없음"
_no = iter(range(1, 20))
s = re.sub(r'<div class="tagline">\d+\. ', lambda m: '<div class="tagline">%d. ' % next(_no), s)

# 진행 경과: 3월 동의서 징구 → 2월 초안 자문접수
s, n = re.subn(r'<li><div class="d">2027년 3월</div><h4>3차 동의서 징구 시작</h4>.*?</li>',
               '<li><div class="d">2027년 2월</div><h4>초안 자문접수</h4></li>', s, count=1, flags=re.S)
assert n == 1, "3월 일정 없음"

# 단지 이름은 '한솔마을 4단지'로 통일(네이버 카페의 고유 이름은 그대로)
s = re.sub(r'한솔(?!4단지재건축카페)\s?(?:마을)?\s?4(?:단지)?', '한솔마을 4단지', s)

os.makedirs(OUT_DIR, exist_ok=True)
open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8").write(s)
og = "/Users/user/Desktop/Claude_j/hansol4-home/og-image.jpg"
if os.path.exists(og):
    shutil.copy(og, os.path.join(OUT_DIR, "og-image.jpg"))
print("ok", len(s))
