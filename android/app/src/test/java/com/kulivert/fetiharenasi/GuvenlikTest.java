package com.kulivert.fetiharenasi;

import static org.junit.Assert.*;
import org.junit.Test;

public class GuvenlikTest {
  static final String A = "https://kulivert.github.io/fetih-arenasi/fetih-arenasi.apk";

  @Test public void oyunSayfalari() {
    for (String u : new String[]{"https://kulivert.github.io/fetih-arenasi", "https://kulivert.github.io/fetih-arenasi/", "https://kulivert.github.io:443/fetih-arenasi/index.html?x=1",
        "https://kulivert.github.io/fetih-arenasi/#error=server_error&error_description=a b|c", "https://KULIVERT.github.io/fetih-arenasi/gizlilik.html"}) assertTrue(u, Guvenlik.oyun(u));
  }

  @Test public void oyunOlmayanlar() {
    for (String u : new String[]{null, "", "about:blank", "http://kulivert.github.io/fetih-arenasi/", "https://kulivert.github.io/baska/", "https://kulivert.github.io/fetih-arenasi-sahte/",
        "https://kulivert.github.io.kotu.example/fetih-arenasi/", "https://kotu.example/kulivert.github.io/fetih-arenasi/", "https://kulivert.github.io@kotu.example/fetih-arenasi/",
        "https://kotu@kulivert.github.io/fetih-arenasi/", "https://kulivert.github.io:8443/fetih-arenasi/", "https://kotu.example\\@kulivert.github.io/fetih-arenasi/",
        "https://kulivert.github.io\\@kotu.example/fetih-arenasi/", "https://kulivert.github.io/fetih-arenasi/../baska/", "https://kulivert.github.io/fetih-arenasi/%2e%2e/baska/",
        "javascript:alert(1)", "file:///android_asset/web/index.html", "content://x/y", "data:text/html,<b>x"}) assertFalse(String.valueOf(u), Guvenlik.oyun(u));
  }

  @Test public void guncellemeAdresi() {
    assertEquals(A, Guvenlik.apk(A));
    assertEquals(A + "?v=6.40", Guvenlik.apk(A + "?v=6.40"));
    for (String u : new String[]{null, "", A + "#x", A + "?v=1&y=2", A + "?url=https://kotu.example", A + "/../kotu.apk", "https://kulivert.github.io/fetih-arenasi/", "https://kulivert.github.io/fetih-arenasi/baska.apk",
        "https://kulivert.github.io/fetih-arenasi/%66etih-arenasi.apk", "https://kulivert.github.io/fetih-arenasi/../baska/fetih-arenasi.apk", "http://kulivert.github.io/fetih-arenasi/fetih-arenasi.apk",
        "https://kulivert.github.io/fetih-arenasi/@kotu.example/x.apk", "https://kulivert.github.io.kotu.example/fetih-arenasi/fetih-arenasi.apk", "https://kulivert.github.io:444/fetih-arenasi/fetih-arenasi.apk"}) assertNull(String.valueOf(u), Guvenlik.apk(u));
  }

  @Test public void disBaglantilar() {
    for (String u : new String[]{"https://creativecommons.org/licenses/by/3.0/", "https://freesound.org/s/250856/", "mailto:destek@example.com?subject=x", "https://x.supabase.co/auth/v1/authorize?provider=google&redirect_to=https%3A%2F%2Fkulivert.github.io%2F"}) assertTrue(u, Guvenlik.disari(u));
    for (String u : new String[]{null, "", "mailto:", "http://ornek.com/", "intent://x#Intent;scheme=https;package=kotu;end", "file:///sdcard/a.html", "content://com.x/y", "market://details?id=x", "javascript:alert(1)",
        "fetiharenasi://giris", "tel:112", "https:///yok", "https://a@kotu.example/", "data:text/html,x"}) assertFalse(String.valueOf(u), Guvenlik.disari(u));
  }
}
