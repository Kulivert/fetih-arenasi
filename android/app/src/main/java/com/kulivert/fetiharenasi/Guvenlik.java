package com.kulivert.fetiharenasi;

import java.net.URI;

/**
 * Adres denetimleri. Android sınıfı kullanmaz, bu yüzden bilgisayarda birim testiyle sınanır (src/test).
 * Kural: startsWith ile bakılmaz; adres ayrıştırılır, https, tam alan adı, varsayılan port ve tam yol aranır.
 */
final class Guvenlik {
  static final String HOST = "kulivert.github.io";
  static final String KAYNAK = "https://" + HOST;
  static final String YOL = "/fetih-arenasi";
  static final String APK_YOL = YOL + "/fetih-arenasi.apk";

  private Guvenlik() {}

  /** https + bizim alan adımız + varsayılan port + kullanıcı bilgisi yok ise ayrıştırılmış adres, değilse null. */
  static URI bizim(String adres) {
    if (adres == null || adres.length() > 4096) return null;
    int k = adres.indexOf('#');
    if (k >= 0) adres = adres.substring(0, k);
    try {
      URI u = new URI(adres); // ters bölü, boşluk ya da bozuk adres burada hata verir
      if (!"https".equalsIgnoreCase(u.getScheme()) || u.getRawUserInfo() != null) return null;
      if (!HOST.equalsIgnoreCase(u.getHost()) || (u.getPort() != -1 && u.getPort() != 443)) return null;
      return u;
    } catch (Exception e) { return null; }
  }

  /** Oyunun kendi sayfalarından biri mi? */
  static boolean oyun(String adres) {
    URI u = bizim(adres);
    String p = u == null ? null : u.getPath();
    return p != null && !p.contains("..") && (p.equals(YOL) || p.startsWith(YOL + "/"));
  }

  /** İndirilebilecek tek dosya sitedeki APK'dır. Uygunsa bizim kurduğumuz adres, değilse null döner. */
  static String apk(String adres) {
    URI u = adres != null && adres.indexOf('#') < 0 ? bizim(adres) : null;
    if (u == null || !APK_YOL.equals(u.getRawPath())) return null;
    String q = u.getRawQuery();
    if (q == null) return KAYNAK + APK_YOL;
    return q.matches("v=[0-9.]{1,12}") ? KAYNAK + APK_YOL + "?" + q : null;
  }

  /** Telefonun kendi uygulamasında açılabilecek dış bağlantı mı? Yalnızca https ve e-posta; intent:, file:, content: gibi adresler açılmaz. */
  static boolean disari(String adres) {
    if (adres == null || adres.length() > 4096) return false;
    String a = adres.toLowerCase(java.util.Locale.ROOT);
    if (a.startsWith("mailto:")) return a.length() > 7;
    if (!a.startsWith("https://")) return false;
    try {
      URI u = new URI(adres.replaceAll("[|{}^`\\[\\]\"<> ]", "_"));
      return u.getHost() != null && u.getRawUserInfo() == null;
    } catch (Exception e) { return false; }
  }
}
