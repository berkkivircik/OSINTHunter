"use strict";

const { test } = require("node:test");
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { runInNewContext } = require("node:vm");

const script = readFileSync(join(__dirname, "../web/i18n.js"), "utf8");

function loadLanguage(browserLanguage, savedLanguage) {
  return runInNewContext(script + "\nI18N", {
    localStorage: { getItem: () => browserLanguage },
    document: { querySelector: () => ({ content: savedLanguage }) },
  });
}

test("uses the saved Turkish setting when this browser has no preference", () => {
  const i18n = loadLanguage(null, "tr");
  assert.equal(i18n.lang, "tr");
  assert.equal(i18n.locale, "tr-TR");
});

test("preserves a valid browser preference and falls back from unknown values", () => {
  assert.equal(loadLanguage("tr", "en").lang, "tr");
  assert.equal(loadLanguage("en", "tr").lang, "en");
  assert.equal(loadLanguage("es", "tr").lang, "es");
  assert.equal(loadLanguage("obsolete", "tr").lang, "tr");
  assert.equal(loadLanguage(null, "obsolete").lang, "es");
  assert.equal(loadLanguage(null, null).lang, "es");
});

test("Turkish templates can reorder the source arguments without changing their values", () => {
  const i18n = loadLanguage("tr", null);
  i18n.load({ text: { "{} perfiles en {} sitios": "{2} sitede {1} profil" } });
  assert.equal(i18n.tr("3 perfiles en 10 sitios"), "10 sitede 3 profil");
});

test("interpolated names containing dollar signs stay literal", () => {
  const i18n = loadLanguage("en", null);
  i18n.load({ text: { "Investigar «{}»": "Investigate “{}”" } });
  assert.equal(i18n.tr("  Investigar «$&»  "), "  Investigate “$&”  ");
});

test("English and Turkish can render the same messages and field names", () => {
  const dictionary = (language) => {
    const file = readFileSync(join(__dirname, "../web/i18n-" + language + ".js"), "utf8");
    return runInNewContext(file + "\nI18N_" + language.toUpperCase());
  };
  const en = dictionary("en");
  const tr = dictionary("tr");
  for (const group of ["text", "keys"]) {
    assert.deepEqual(Object.keys(tr[group]).sort(), Object.keys(en[group]).sort());
  }
});
