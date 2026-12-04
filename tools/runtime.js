/* Small runtime for the portfolio page: renders the template with the
   Component's values and patches the live page in place on every change. */
(function () {
  'use strict';
  let comp = null, root = null, tpl = null, pending = false;

  window.DCLogic = class DCLogic {
    constructor(props) { this.props = props || {}; this.state = {}; }
    setState(u) {
      Object.assign(this.state, typeof u === 'function' ? u(this.state) : u);
      schedule();
    }
  };

  function schedule() {
    if (pending) return;
    pending = true;
    queueMicrotask(() => { pending = false; update(); });
  }

  function lookup(path, scope) {
    path = path.trim();
    if (path === 'true') return true;
    if (path === 'false') return false;
    const parts = path.split('.');
    let v;
    for (let s = scope; s; s = s.__parent) {
      if (Object.prototype.hasOwnProperty.call(s, parts[0])) { v = s[parts[0]]; break; }
    }
    for (let i = 1; i < parts.length && v != null; i++) v = v[parts[i]];
    return v;
  }

  const HOLE = /\{\{([^}]*)\}\}/g;
  const ONE = /^\{\{([^}]*)\}\}$/;
  function interp(str, scope) {
    return str.replace(HOLE, (_, p) => { const v = lookup(p, scope); return v == null ? '' : String(v); });
  }

  function build(node, scope, out) {
    if (node.nodeType === 3) { out.push(document.createTextNode(interp(node.data, scope))); return; }
    if (node.nodeType !== 1) return;
    const tag = node.localName;
    if (tag === 'sc-if') {
      if (lookup(node.getAttribute('value').replace(ONE, '$1'), scope)) kids(node, scope, out);
      return;
    }
    if (tag === 'sc-for') {
      const list = lookup(node.getAttribute('list').replace(ONE, '$1'), scope) || [];
      const as = node.getAttribute('as');
      list.forEach((item, i) => kids(node, { __parent: scope, [as]: item, $index: i }, out));
      return;
    }
    const el = document.createElementNS(node.namespaceURI, node.tagName.toLowerCase() === tag ? tag : node.tagName);
    for (const a of node.attributes) {
      if (a.name.startsWith('hint-')) continue;
      const m = a.value.match(ONE);
      if (a.name.startsWith('on') && m) {
        const fn = lookup(m[1], scope);
        if (typeof fn === 'function') (el.__h || (el.__h = {}))[a.name.slice(2).toLowerCase()] = fn;
        continue;
      }
      el.setAttribute(a.name, interp(a.value, scope));
    }
    const sub = [];
    kids(node, scope, sub);
    for (const c of sub) el.appendChild(c);
    out.push(el);
  }
  function kids(node, scope, out) {
    const src = node.localName === 'template' ? node.content : node;
    for (const c of src.childNodes) build(c, scope, out);
  }

  function listen(el, h) {
    el.__h = h;
    if (!h) return;
    const have = el.__ht || (el.__ht = new Set());
    for (const type of Object.keys(h)) {
      if (have.has(type)) continue;
      have.add(type);
      el.addEventListener(type, (e) => { const f = el.__h && el.__h[type]; if (f) f(e); });
    }
  }

  function same(a, b) {
    return a.nodeType === b.nodeType && (a.nodeType !== 1 || (a.namespaceURI === b.namespaceURI && a.localName === b.localName));
  }
  function morph(a, b) {
    for (const at of [...a.attributes]) if (!b.hasAttribute(at.name)) a.removeAttribute(at.name);
    for (const at of b.attributes) if (a.getAttribute(at.name) !== at.value) a.setAttribute(at.name, at.value);
    listen(a, b.__h);
    patch(a, [...b.childNodes]);
  }
  function patch(parent, fresh) {
    const live = parent.childNodes;
    fresh.forEach((f, i) => {
      const cur = live[i];
      if (!cur) { parent.appendChild(f); adopt(f); }
      else if (!same(cur, f)) { parent.replaceChild(f, cur); adopt(f); }
      else if (cur.nodeType === 3) { if (cur.data !== f.data) cur.data = f.data; }
      else morph(cur, f);
    });
    while (live.length > fresh.length) parent.removeChild(parent.lastChild);
  }
  function adopt(el) {
    if (el.nodeType !== 1) return;
    if (el.__h) { const h = el.__h; el.__h = null; listen(el, h); }
    for (const c of el.children) adopt(c);
  }

  function update() {
    const out = [];
    kids(tpl, comp.renderVals(), out);
    patch(root, out);
  }

  window.mountDC = function (Component, rootEl, tplEl) {
    root = rootEl; tpl = tplEl;
    comp = new Component({});
    update();
    if (comp.componentDidMount) comp.componentDidMount();
  };
})();
