// Every game on this site shares one browser storage (same website), so this file gives each game its own
// space. Loaded first in each game's <head>. A game saving "best" really saves "sg:<game-folder>:best",
// which lets the home page reset one game's progress without touching the others.
// Saves made before this was added are copied into the game's space the first time the game reads them,
// and the home page moves any that are left (see legacy-saves.js).
(function () {
  var m = location.pathname.match(/\/games\/([^\/]+)\//);
  if (!m || typeof Storage === "undefined") return;
  var ns = "sg:" + decodeURIComponent(m[1]) + ":";
  var P = Storage.prototype;
  var get = P.getItem, set = P.setItem, rem = P.removeItem, key = P.key, clr = P.clear;
  var lenDesc = Object.getOwnPropertyDescriptor(P, "length");
  var len = lenDesc && lenDesc.get;
  function isLocal(t) { try { return t === window.localStorage; } catch (e) { return false; } }
  function mine(t) {
    var out = [], n = len.call(t);
    for (var i = 0; i < n; i++) { var k = key.call(t, i); if (k && k.indexOf(ns) === 0) out.push(k.slice(ns.length)); }
    return out;
  }
  P.getItem = function (k) {
    if (!isLocal(this)) return get.call(this, k);
    k = String(k);
    var v = get.call(this, ns + k);
    if (v === null && k.indexOf("sg:") !== 0) {
      var old = get.call(this, k);
      if (old !== null) { set.call(this, ns + k, old); v = old; }   // the home page removes the old copy
    }
    return v;
  };
  P.setItem = function (k, v) { return isLocal(this) ? set.call(this, ns + String(k), v) : set.call(this, k, v); };
  P.removeItem = function (k) { return isLocal(this) ? rem.call(this, ns + String(k)) : rem.call(this, k); };
  P.key = function (i) { if (!isLocal(this)) return key.call(this, i); var a = mine(this); return i < a.length ? a[i] : null; };
  P.clear = function () { if (!isLocal(this)) return clr.call(this); var t = this; mine(t).forEach(function (k) { rem.call(t, ns + k); }); };
  if (len) Object.defineProperty(P, "length", { configurable: true, get: function () { return isLocal(this) ? mine(this).length : len.call(this); } });
})();
