"""Patch First, Together and Plan for #686 (edges, errors, second clock). Run: python3 patch.py <project dir>.
Reads the pristine copies from ./orig, writes into <project dir>."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]


def sub(s, old, new, count=1):
    n = s.count(old)
    assert n == count, (old[:80], n)
    return s.replace(old, new)


def load(name):
    return open(os.path.join(HERE, 'orig', name), encoding='utf-8').read()


def save(name, s):
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(s)


BACK = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12.5 4.5 7 10l5.5 5.5"></path></svg>'
WIFI_OFF = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" style="flex-shrink:0"><path d="M2.5 7.5a11 11 0 0 1 4-2.4M9.5 4.5a11 11 0 0 1 8 3M5 10.5a7 7 0 0 1 3-1.6M12.5 9.2a7 7 0 0 1 2.5 1.3M7.8 13.3a3 3 0 0 1 4.4 0"></path><path d="M3 3l14 14"></path><circle cx="10" cy="16" r=".6" fill="currentColor"></circle></svg>'
CLOCK = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" style="flex-shrink:0"><circle cx="10" cy="10" r="7.5"></circle><path d="M10 6v4.5l3 2"></path></svg>'
ERR = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" style="flex-shrink:0"><circle cx="10" cy="10" r="7.5"></circle><path d="M10 6v5M10 13.5v.5"></path></svg>'

# ---------------------------------------------------------------- First
s = load('First.dc.html')
s = sub(s, '"step": {"editor": "enum", "options": ["link", ', '"step": {"editor": "enum", "options": ["link", "ended", ')
s = sub(s, '"error": {"editor": "boolean", "default": false}', '"error": {"editor": "boolean", "default": false}, "reason": {"editor": "enum", "options": ["expired", "used", "cancelled"], "default": "expired"}, "web": {"editor": "enum", "options": ["no", "yes"], "default": "no"}')

ENDED = '''
  <!-- ============ A join link that no longer works: says which way, then offers the waitlist. Opens in the browser, like every join link. ============ -->
  <sc-if value="{{s.ended}}" hint-placeholder-val="{{false}}">
    <div style="display:flex;flex-direction:column;gap:28px;padding:40px 16px 0">
      <div style="width:56px;height:56px;border-radius:999px;background:var(--surface-sunk);color:var(--text);display:flex;align-items:center;justify-content:center"><svg aria-hidden="true" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 14a4.5 4.5 0 0 0 6.4 0l3-3a4.5 4.5 0 0 0-6.4-6.4l-1 1"></path><path d="M14 10a4.5 4.5 0 0 0-6.4 0l-3 3a4.5 4.5 0 0 0 6.4 6.4l1-1"></path><path d="M3 3l18 18"></path></svg></div>
      <div style="display:flex;flex-direction:column;gap:12px">
        <p class="smallBold" style="color:var(--gold-text)">{{t.city}}</p>
        <h1 style="font-family:var(--font-display);font-weight:400;font-size:34px;line-height:44px">{{end.h}}</h1>
        <p class="fr-lede">{{end.lede}}</p>
        <sc-if value="{{end.signin}}" hint-placeholder-val="{{false}}"><a href="First-email.dc.html" class="fr-link">{{end.signin}}</a></sc-if>
      </div>
    </div>
    <div class="fr-dock">
      <p class="small" style="text-align:center;color:var(--text-muted);padding-bottom:4px">{{t.endHint}}</p>
      <a href="First-waitlist.dc.html" class="is-button">{{t.endGo}}</a>
      <a href="Plans.dc.html" class="fr-text-btn">{{t.linkLook}}</a>
    </div>
  </sc-if>

  <!-- ============ Sign-in: email, then the code.'''
s = sub(s, '\n  <!-- ============ Sign-in: email, then the code.', ENDED)

# The confirmation in a browser: no push, so the dock offers the app instead (notifications.md: no browser push at any stage).
OLD_DOCK = '''      <a href="Plan-signed.dc.html" class="is-button">{{t.pushOn}}</a>
      <a href="Plan-signed.dc.html" class="fr-text-btn" style="flex-direction:column;gap:0;font-size:15px">{{t.pushOff}}</a>'''
NEW_DOCK = '''      <a href="{{doneGoHref}}" class="is-button">{{doneGo}}</a>
      <a href="Plan-signed.dc.html" class="fr-text-btn" style="flex-direction:column;gap:0;font-size:15px">{{t.pushOff}}</a>'''
s = sub(s, OLD_DOCK, NEW_DOCK)
s = sub(s, '<p class="smallBold">{{t.pushH}}</p>\n          <p class="small" style="color:var(--text-muted)">{{t.pushBody}}</p>',
        '<p class="smallBold">{{doneH2}}</p>\n          <p class="small" style="color:var(--text-muted)">{{doneBody}}</p>')
s = sub(s, "    const code = error ? '481930' : '481';",
        "    const code = error ? '481930' : '481';\n    const web = this.props.web === 'yes';\n    const reason = this.props.reason ?? 'expired';")
s = sub(s, '      profile: at >= 0,',
        '''      profile: at >= 0,
      // A link that no longer works: expired after 14 days, used by someone else, or cancelled by the member (people.md).
      end: { h: t['end_' + reason + 'H'], lede: t['end_' + reason], signin: reason === 'used' ? t.endSignin : '' },
      doneH2: web ? t.webH : t.pushH,
      doneBody: web ? t.webBody : t.pushBody,
      doneGo: web ? t.webGo : t.pushOn,
      doneGoHref: web ? 'Plan-signed.dc.html' : 'Plan-signed.dc.html',''')
EN_END = '''    linkGo: 'Take your place', linkLook: 'Look at the plans first',
    end_expiredH: 'This join link has run out',
    end_expired: "Linh's link was good for 14 days and ran out on Wednesday 9 December. Ask Linh for a new one, or join the waitlist.",
    end_usedH: 'This join link has been used',
    end_used: 'Each join link lets one person in, and someone has joined with this one. Ask Linh for another, or join the waitlist.',
    end_cancelledH: 'Linh cancelled this join link',
    end_cancelled: 'Ask Linh for a new one, or join the waitlist.',
    endSignin: 'Joined with it yourself? Sign in',
    endGo: 'Join the waitlist', endHint: "We'll email you when your place opens. A new link from Linh skips the wait.",
    webH: "We'll email you your invitation", webBody: 'It goes to ana@example.com and waits 48 hours. The app also tells you by notification, and when your group writes.',
    webGo: 'Get the app','''
s = sub(s, "    linkGo: 'Take your place', linkLook: 'Look at the plans first',", EN_END)
VI_END = '''    linkGo: 'Nhận chỗ của bạn', linkLook: 'Xem các kế hoạch trước',
    end_expiredH: 'Liên kết mời này đã hết hạn',
    end_expired: 'Liên kết của Linh có hiệu lực 14 ngày và đã hết hạn vào thứ Tư, 9 tháng 12. Hãy xin Linh một liên kết mới, hoặc vào danh sách chờ.',
    end_usedH: 'Liên kết mời này đã được dùng',
    end_used: 'Mỗi liên kết mời chỉ dành cho một người, và đã có người tham gia bằng liên kết này. Hãy xin Linh liên kết khác, hoặc vào danh sách chờ.',
    end_cancelledH: 'Linh đã hủy liên kết mời này',
    end_cancelled: 'Hãy xin Linh một liên kết mới, hoặc vào danh sách chờ.',
    endSignin: 'Bạn đã tham gia bằng liên kết này? Đăng nhập',
    endGo: 'Vào danh sách chờ', endHint: 'Chúng tôi sẽ email khi đến lượt bạn. Liên kết mới của Linh giúp bạn khỏi phải chờ.',
    webH: 'Chúng tôi sẽ gửi lời mời qua email', webBody: 'Lời mời gửi đến ana@example.com và chờ 48 giờ. Ứng dụng còn báo bạn bằng thông báo, và khi nhóm nhắn tin.',
    webGo: 'Tải ứng dụng','''
s = sub(s, "    linkGo: 'Nhận chỗ của bạn', linkLook: 'Xem các kế hoạch trước',", VI_END)
s = sub(s, "const STEPS = ['link', ", "const STEPS = ['link', 'ended', ")
save('First.dc.html', s)

# ---------------------------------------------------------------- Together
s = load('Together.dc.html')
s = sub(s, '"lang": {"editor": "enum", "options": ["en", "vi"], "default": "en"}, "$preview"',
        '"lang": {"editor": "enum", "options": ["en", "vi"], "default": "en"}, "mode": {"editor": "enum", "options": ["normal", "offline", "error", "clock"], "default": "normal"}, "$preview"')
s = sub(s, '.tg-chip.is-quiet{background:var(--surface-sunk);color:var(--text)}',
        '''.tg-chip.is-quiet{background:var(--surface-sunk);color:var(--text)}
.tg-line{margin:0 16px;padding:12px 16px;border-radius:12px;display:flex;gap:12px;align-items:flex-start;font:500 14px/20px var(--font-sans);background:var(--surface-sunk)}
.tg-line button{border:0;background:transparent;padding:0;margin-left:4px;font:700 14px/20px var(--font-sans);color:var(--link);cursor:pointer;min-height:20px}
.tg-btns .is-button[disabled],.tg-no[disabled]{opacity:.4;cursor:default}
.tg-err{display:flex;gap:8px;align-items:flex-start;margin-top:8px;font:700 14px/20px var(--font-sans);color:var(--red-text)}
.tg-your{color:var(--text-muted)}''')
# The one-line state sits under the title, as the plans list's states do (app-shape.md: states are one line).
s = sub(s, '''    <h1 style="font-family:var(--font-display);font-weight:400;font-size:34px;line-height:44px">{{t.together}}</h1>
  </header>''', '''    <h1 style="font-family:var(--font-display);font-weight:400;font-size:34px;line-height:44px">{{t.together}}</h1>
  </header>
  <sc-if value="{{offline}}" hint-placeholder-val="{{false}}">
    <p class="tg-line" role="status">''' + WIFI_OFF + '''<span>{{t.offline}}</span></p>
  </sc-if>
  <sc-if value="{{clock}}" hint-placeholder-val="{{false}}">
    <p class="tg-line" role="status">''' + CLOCK + '''<span>{{t.clockLine}}</span></p>
  </sc-if>''')
s = sub(s, '''            <p class="default">{{c.when}}</p>''', '''            <p class="default">{{c.when}}</p>
            <sc-if value="{{c.yours}}" hint-placeholder-val="{{false}}"><p class="small tg-your">{{c.yours}}</p></sc-if>''')
s = sub(s, '''              <button type="button" class="is-button" onClick="{{c.onYes}}">{{c.yes}}</button>
              <button type="button" class="tg-no" onClick="{{c.onNo}}">{{c.no}}</button>
            </div>''', '''              <button type="button" class="is-button" onClick="{{c.onYes}}" disabled="{{c.off}}">{{c.yes}}</button>
              <button type="button" class="tg-no" onClick="{{c.onNo}}" disabled="{{c.off}}">{{c.no}}</button>
            </div>
            <sc-if value="{{c.offNote}}" hint-placeholder-val="{{false}}"><p class="small" style="color:var(--text-muted);margin-top:8px">{{c.offNote}}</p></sc-if>
            <sc-if value="{{c.err}}" hint-placeholder-val="{{false}}"><p class="tg-err" role="alert">''' + ERR + '''<span>{{c.err}}</span></p></sc-if>''')
s = sub(s, '''              <span class="small" style="color:var(--text-muted)">{{r.line}}</span>''', '''              <span class="small" style="color:var(--text-muted)">{{r.line}}</span>
              <sc-if value="{{r.yours}}" hint-placeholder-val="{{false}}"><span class="small tg-your">{{r.yours}}</span></sc-if>''')
s = sub(s, '''    const cards = t.cards.map((c) => ({
      ...c,
      open: !a[c.k],''', '''    const mode = this.props.mode ?? 'normal';
    const offline = mode === 'offline';
    const clock = mode === 'clock';
    const cards = t.cards.map((c, i) => ({
      ...c,
      // Offline, answering waits for a connection; the card says so rather than queueing an answer the person can't see go.
      off: offline ? 'disabled' : null,
      offNote: offline ? t.offNote : '',
      // A failed answer leaves the card open, with the error under its buttons; tapping again retries.
      err: mode === 'error' && i === 0 ? t.err : '',
      yours: clock ? c.yours : '',
      eyebrow: clock && c.eyebrowYours ? c.eyebrowYours : c.eyebrow,
      open: !a[c.k],''')
s = sub(s, '''    const row = (r) => ({
      ...r,''', '''    const row = (r) => ({
      ...r,
      yours: clock ? r.yours : '',''')
s = sub(s, '''      lang, t, cards,''', '''      lang, t, cards, offline, clock,''')
# Clock: Ana's phone is on Lisbon time (UTC+0), seven hours behind the city. Each time keeps the city's clock first; hers follows, with the day when it differs.
s = sub(s, '''    needs: 'Needs you', coming: 'Coming up', seePlan: 'See the plan', undo: 'Undo',''',
        '''    needs: 'Needs you', coming: 'Coming up', seePlan: 'See the plan', undo: 'Undo',
    offline: "You're offline. This is Together as of 18:40.",
    offNote: 'Answering needs a connection.',
    err: "Your answer didn't go through. Check your connection and tap again.",
    clockLine: "Times are Da Nang–Hoi An's. Your phone is 7 hours behind, so your time is beside them.",''')
s = sub(s, '''        title: 'Bánh xèo, then throw a cup on the wheel', when: 'Saturday 5\\u00a0December, 17:30–20:45',''',
        '''        eyebrowYours: 'Can you go? Answer by Fri 4\\u00a0Dec, 19:00 (12:00 your time)',
        title: 'Bánh xèo, then throw a cup on the wheel', when: 'Saturday 5\\u00a0December, 17:30–20:45', yours: '10:30–13:45 your time',''')
s = sub(s, '''        title: 'The fish market at dawn, a sunrise paddle, then mì Quảng', when: 'Saturday 5\\u00a0December, 05:00–08:45',''',
        '''        eyebrowYours: 'A seat is free. Answer by Thu 3\\u00a0Dec, 19:00 (12:00 your time)',
        title: 'The fish market at dawn, a sunrise paddle, then mì Quảng', when: 'Saturday 5\\u00a0December, 05:00–08:45', yours: 'Friday 4\\u00a0December, 22:00–01:45 your time',''')
s = sub(s, '''line: 'Free to cancel until 17:00 today', href: 'Outing-going.dc.html' },''',
        '''line: 'Free to cancel until 17:00 today', yours: 'Starts 10:00 your time', href: 'Outing-going.dc.html' },''')
s = sub(s, '''line: 'You went on Thursday 26\\u00a0November', href: 'Feedback.dc.html' },''',
        '''line: 'You went on Thursday 26\\u00a0November', yours: 'Closes 12:15 your time', href: 'Feedback.dc.html' },''')
s = sub(s, '''    needs: 'Cần bạn trả lời', coming: 'Sắp tới', seePlan: 'Xem kế hoạch', undo: 'Hoàn tác',''',
        '''    needs: 'Cần bạn trả lời', coming: 'Sắp tới', seePlan: 'Xem kế hoạch', undo: 'Hoàn tác',
    offline: 'Bạn đang ngoại tuyến. Đây là Cùng nhau lúc 18:40.',
    offNote: 'Cần có kết nối để trả lời.',
    err: 'Câu trả lời chưa gửi được. Kiểm tra kết nối rồi bấm lại.',
    clockLine: 'Giờ theo Đà Nẵng–Hội An. Điện thoại của bạn chậm hơn 7 giờ, nên giờ của bạn ở bên cạnh.',''')
save('Together.dc.html', s)

# ---------------------------------------------------------------- Plan
s = load('Plan.dc.html')
s = sub(s, '"plan": {"editor": "enum", "options": ["pottery", "ride", "beach"], "default": "pottery"}, "$preview"',
        '"plan": {"editor": "enum", "options": ["pottery", "ride", "beach"], "default": "pottery"}, "mode": {"editor": "enum", "options": ["normal", "offline", "clock"], "default": "normal"}, "$preview"')
s = sub(s, '.ow-divider::after{content:"";flex:1;height:1px;background:var(--line)}',
        '''.ow-divider::after{content:"";flex:1;height:1px;background:var(--line)}
.ow-line{margin:0 16px;padding:12px 16px;border-radius:12px;display:flex;gap:12px;align-items:flex-start;font:500 14px/20px var(--font-sans);background:var(--surface-sunk)}
.pp-strip .is-button[aria-disabled="true"]{opacity:.45;cursor:default}
.ow-your{opacity:.85}''')
s = sub(s, '''  <sc-if value="{{outing}}" hint-placeholder-val="{{false}}">
    <section class="pp-strip" aria-label="{{t.o.yours}}">''', '''  <sc-if value="{{outing}}" hint-placeholder-val="{{false}}">
    <sc-if value="{{offline}}" hint-placeholder-val="{{false}}">
      <p class="ow-line" role="status">''' + WIFI_OFF + '''<span>{{t.o.offline}}</span></p>
    </sc-if>
    <section class="pp-strip" aria-label="{{t.o.yours}}">''')
s = sub(s, '''      <p class="small">{{o.sub}}</p>''', '''      <p class="small">{{o.sub}}</p>
      <sc-if value="{{o.yours}}" hint-placeholder-val="{{false}}"><p class="small ow-your">{{o.yours}}</p></sc-if>''')
s = sub(s, '''        <div class="ow-btns is-one"><a href="Outing-here.dc.html" class="is-button">{{t.o.imHere}}</a></div>''',
        '''        <div class="ow-btns is-one"><a href="Outing-here.dc.html" class="is-button" aria-disabled="{{o.checkOff}}">{{t.o.imHere}}</a></div>
        <sc-if value="{{o.checkNote}}" hint-placeholder-val="{{false}}"><p class="small" style="font-weight:700">{{o.checkNote}}</p></sc-if>''')
s = sub(s, '''        <p class="smallBold">{{t.o.chatHead}}</p>
        <p class="small" style="color:var(--text-muted)">{{t.o.chatBody}}</p>''', '''        <p class="smallBold">{{t.o.chatHead}}</p>
        <p class="small" style="color:var(--text-muted)">{{chatBody}}</p>''')
s = sub(s, '''    const o = outing ? outingVals(who, t, lang) : {};
    return {
      outing, o,''', '''    const mode = this.props.mode ?? 'normal';
    const offline = outing && mode === 'offline';
    const o = outing ? outingVals(who, t, lang) : {};
    // Offline on the day: the outing shows from its last copy; check-in needs a connection, so "I'm here" waits (outings.md).
    if (offline) Object.assign(o, { checkOff: 'true', checkNote: t.o.checkOffline, cancel: '', foot: t.o.footOffline });
    // The second clock: the device is in another time zone, so its own time follows the city's, in the strip only.
    // The plan below stays on the city's clock: it is the same page anyone sees.
    if (outing && mode === 'clock') Object.assign(o, (t.o.clock || {})[who] || {});
    return {
      outing, o, offline,
      chatBody: offline ? t.o.chatOffline : t.o.chatBody,''')
s = sub(s, '''      height: HEIGHT[plan === 'ride' || plan === 'beach' ? plan : who] + (lang === 'vi' ? (outing ? 160 : 80) : 0),''',
        '''      height: HEIGHT[plan === 'ride' || plan === 'beach' ? plan : who] + (lang === 'vi' ? (outing ? 160 : 80) : 0) + (offline ? (lang === 'vi' ? 140 : 120) : 0) + (outing && mode === 'clock' ? 40 : 0),''')
s = sub(s, '''      imHere: "I'm here", giveFeedback: 'How was it?', report: 'Report someone',''',
        '''      imHere: "I'm here", giveFeedback: 'How was it?', report: 'Report someone',
      offline: "You're offline. This is your outing as of 16:52: the stops, the meeting point and the group.",
      checkOffline: 'Check-in needs a connection. Tap when you have signal.',
      footOffline: 'Cancelling needs a connection too.',
      chatOffline: "You're offline. Messages send once you're back.",
      clock: {
        going: { yours: 'Your time: 10:30–13:45', foot: 'Free to cancel until Friday 4 December, 17:30 (10:30 your time).' },
        day: { when: 'Today, 17:30', sub: 'Starts in 22 minutes · Chè Liên, 189 Hoàng Diệu', yours: 'Your time: 10:30' },
      },''')
s = sub(s, '''      imHere: 'Điểm danh', giveFeedback: 'Buổi đi thế nào?', report: 'Báo cáo một người',''',
        '''      imHere: 'Điểm danh', giveFeedback: 'Buổi đi thế nào?', report: 'Báo cáo một người',
      offline: 'Bạn đang ngoại tuyến. Đây là buổi đi của bạn lúc 16:52: các điểm dừng, điểm hẹn và nhóm.',
      checkOffline: 'Cần có kết nối để điểm danh. Bấm lại khi có sóng.',
      footOffline: 'Hủy cũng cần có kết nối.',
      chatOffline: 'Bạn đang ngoại tuyến. Tin nhắn sẽ gửi khi có kết nối.',
      clock: {
        going: { yours: 'Giờ của bạn: 10:30–13:45', foot: 'Hủy miễn phí đến 17:30\\u00a0thứ\\u00a0Sáu, 4 tháng 12 (10:30 giờ của bạn).' },
      },''')
save('Plan.dc.html', s)
print('patched')
