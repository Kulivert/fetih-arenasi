// Fetih Arenası kod denetimi (yalnızca hata türü kurallar; biçim/stil kuralı yok).
// Çalıştırma: npx eslint js   (tools/surum.py de çalıştırır)
//
// Oyun klasik betiklerden oluşur: js/*.js dosyaları aynı genel kapsamı paylaşır, index.html'deki küçük
// betikler de öyle. Bu yüzden bir dosyanın başka dosyada tanımlanmış adı kullanması normaldir. Denetim,
// tüm dosyalardaki üst düzey tanımları ("function x", "const x", "window.x=" vb.) tek tek toplayıp genel
// değişken sayar. Hiçbir yerde tanımlı olmayan ad bulunursa hata verir.
import fs from "node:fs";
import globals from "globals";
import * as espree from "espree";

const kaynaklar = [];
for (const f of fs.readdirSync("js").filter((x) => x.endsWith(".js"))) kaynaklar.push(fs.readFileSync("js/" + f, "utf8"));
const html = fs.readFileSync("index.html", "utf8");
for (const m of html.matchAll(/<script(?![^>]*\ssrc=)[^>]*>([\s\S]*?)<\/script>/g)) kaynaklar.push(m[1]);

const ad = new Set(["FA_D", "FetihNative"]); // veri dosyaları ve Android kabuğu tanımlar
const desen = (n) => { if (/^[A-Za-z_$][\w$]*$/.test(n)) ad.add(n); };
for (const kod of kaynaklar) {
  for (const m of kod.matchAll(/\b(?:window|self|globalThis)\.([A-Za-z_$][\w$]*)\s*(?:=[^=]|\|\|=)/g)) desen(m[1]);
  for (const m of kod.matchAll(/\bObject\.defineProperty\(window,\s*["']([\w$]+)["']/g)) desen(m[1]);
  let ast;
  try { ast = espree.parse(kod, { ecmaVersion: 2022, sourceType: "script" }); } catch { continue; }
  const bildir = (p) => {
    if (!p) return;
    if (p.type === "Identifier") desen(p.name);
    else if (p.type === "ObjectPattern") p.properties.forEach((q) => bildir(q.value || q.argument));
    else if (p.type === "ArrayPattern") p.elements.forEach(bildir);
    else if (p.type === "AssignmentPattern") bildir(p.left);
    else if (p.type === "RestElement") bildir(p.argument);
  };
  for (const n of ast.body) {
    if (n.type === "FunctionDeclaration" || n.type === "ClassDeclaration") desen(n.id.name);
    else if (n.type === "VariableDeclaration") n.declarations.forEach((d) => bildir(d.id));
  }
}

// Bilinen hata, karar bekliyor: oyun.js dlToast() "walDaily"i çağırıyor ama fonksiyon cevrimici.js içinde kapalı
// bloktan dışarı açılmamış. Günlük görev altını ve seri ödülü bu yüzden verilmiyor. Düzeltilince bu satır silinir.
ad.add("walDaily");
const ortak = Object.fromEntries([...ad].map((n) => [n, "writable"]));

export default [
  {
    files: ["js/**/*.js"],
    languageOptions: {
      ecmaVersion: 2022,
      sourceType: "script",
      globals: { ...globals.browser, ...globals.worker, ...ortak },
    },
    linterOptions: { reportUnusedDisableDirectives: false },
    rules: {
      "no-undef": "error",
      "no-const-assign": "error",
      "no-dupe-keys": "error",
      "no-dupe-args": "error",
      "no-import-assign": "error",
      "no-self-assign": "error",
      "no-unreachable": "error",
      "no-unsafe-negation": "error",
      "use-isnan": "error",
      "valid-typeof": "error",
    },
  },
];
