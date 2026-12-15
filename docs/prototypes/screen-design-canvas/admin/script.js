class Component extends DCLogic {
  renderVals() {
    const screen = this.props.screen ?? 'queue';
    // Dialogs draw over the page they came from, so each one also turns on its parent page.
    const parent = { sendback: 'review', swap: 'plan', withdraw: 'plan', retire: 'piece' }[screen] || screen;
    const s = {}; s[screen] = true;
    s.reviewBase = parent === 'review'; s.planBase = parent === 'plan'; s.pieceBase = parent === 'piece';
    const gate = screen === 'signin' || screen === 'enrol' || screen === 'step';
    const navOf = { queue: 'q', review: 'q', accuracy: 'q', plans: 'p', plan: 'p', piece: 'pc', pieces: 'pc' }[parent];
    return {
      theme: this.props.theme ?? 'light',
      s, shell: !gate,
      nav: { q: navOf === 'q' ? 'is-on' : '', p: navOf === 'p' ? 'is-on' : '', pc: navOf === 'pc' ? 'is-on' : '' },
      height: HEIGHTS[parent] || 900,
      pieces: PIECES.map((p) => ({ ...p, cls: CLS[p.state] || '', href: p.name === 'Xí mà stall' ? 'Admin-piece.dc.html' : 'Admin-pieces.dc.html' })),
      plans: PLANS.map((p) => ({ ...p, cls: CLS[p.state.split(' ·')[0]] || '', href: p.title.startsWith('Black sesame') ? 'Admin-plan.dc.html' : 'Admin-plans.dc.html' })),
    };
  }
}
const HEIGHTS = { signin: 800, enrol: 1000, step: 800, queue: 920, review: 1560, accuracy: 1080, plans: 1100, pieces: 1180, plan: 1080, piece: 1120 };
const CLS = { Open: 'is-open', Closed: 'is-doubt', Retired: 'is-gone', Doubted: 'is-doubt', Vouched: 'is-open', 'Re-check due': 'is-review' };
// The twelve Da Nang–Hoi An plans as they stand on Wednesday 2 December (sample states).
const PLANS = [
  { title: 'Bánh xèo, then throw a cup on the wheel', area: 'Hải Châu', state: 'Open · edit in review', ran: '14', friend: '4.7' },
  { title: 'Black sesame chè in an alley, then over the bridge to Cẩm Nam', area: 'Hội An', state: 'Closed · piece doubted', ran: '3', friend: '5.0' },
  { title: 'Make a lantern, black sesame chè, then over the bridge to Cẩm Nam', area: 'Hội An', state: 'Closed · being edited', ran: '2', friend: '4.0' },
  { title: 'The fish market on the sand at Mân Thái, then mì Quảng', area: 'Sơn Trà', state: 'Open', ran: '9', friend: '4.0' },
  { title: 'The fish market at dawn, a sunrise paddle, then mì Quảng', area: 'Sơn Trà', state: 'Open', ran: '6', friend: '4.8' },
  { title: 'Bánh xèo at the end of the alley, then durian chè', area: 'Hải Châu', state: 'Open', ran: '11', friend: '4.3' },
  { title: 'The Old Town lanes while the motorbikes are out, then mì Quảng', area: 'Hội An', state: 'Open', ran: '7', friend: '4.1' },
  { title: 'Lady Buddha at opening time, then bánh mì and coffee', area: 'Sơn Trà', state: 'Open', ran: '5', friend: '3.9' },
  { title: 'Home cooking on Lê Hồng Phong, then the river after dark', area: 'Hải Châu', state: 'Retired · rated poorly', ran: '2', friend: '2.0' },
  { title: 'Garden dinner and gelato on Trần Phú', area: 'Hải Châu', state: 'Retired · rated poorly', ran: '1', friend: '2.0' },
  { title: 'Mỹ Khê beachfront at first light, coffee down an alley', area: 'Sơn Trà', state: 'Retired · rated poorly', ran: '2', friend: '2.0' },
  { title: 'Night market, dinner by the river, a walk on the promenade', area: 'Hội An', state: 'Retired · rated poorly', ran: '1', friend: '1.0' },
];
// Pieces in use, soonest due first (sample states and dates).
const PIECES = [
  { name: 'Mì Quảng Nia', kind: 'Food stop', area: 'Sơn Trà', state: 'Re-check due', next: 'Doubted on 6 Dec', plans: '2' },
  { name: 'Xí mà stall', kind: 'Food stop', area: 'Hội An', state: 'Doubted', next: 'Retires 10 Dec', plans: '2' },
  { name: 'Da Nang Cathedral front gate', kind: 'Meeting point', area: 'Hải Châu', state: 'Re-check due', next: 'Doubted on 20 Dec', plans: '0' },
  { name: 'Mân Thái fish market at dawn', kind: 'Activity', area: 'Sơn Trà', state: 'Vouched', next: 'Re-check 8 Jan', plans: '2' },
  { name: 'Bánh xèo Bà Dưỡng', kind: 'Food stop', area: 'Hải Châu', state: 'Vouched', next: 'Re-check 2 Feb', plans: '2' },
  { name: 'The Cẩm Nam bridge', kind: 'Stretch', area: 'Hội An', state: 'Vouched', next: 'Re-check 12 Mar', plans: '2' },
  { name: 'Chè Liên', kind: 'Food stop', area: 'Hải Châu', state: 'Vouched', next: 'Re-check 2 Feb', plans: '1' },
  { name: 'Chè Liên shopfront', kind: 'Meeting point', area: 'Hải Châu', state: 'Vouched', next: 'Re-check 2 May', plans: '1' },
  { name: 'Hằng Dũng lantern class', kind: 'Activity', area: 'Hội An', state: 'Vouched', next: 'Re-check 20 May', plans: '1' },
  { name: 'Gốm An Nhiên', kind: 'Activity', area: 'Hải Châu', state: 'Vouched', next: 'Re-check 4 Jun', plans: '1' },
  { name: 'Hoàng Diệu, K280 to Nguyễn Chí Thanh', kind: 'Stretch', area: 'Hải Châu', state: 'Vouched', next: 'Re-check 4 Jun', plans: '1' },
  { name: 'The Kazik statue', kind: 'Meeting point', area: 'Hội An', state: 'Vouched', next: 'Re-check 1 Sep', plans: '2' },
];
