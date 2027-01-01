package com.kulivert.fetiharenasi;

import android.app.Activity;
import android.app.DownloadManager;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.provider.Settings;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebResourceError;
import android.webkit.RenderProcessGoneDetail;
import android.net.ConnectivityManager;
import android.net.Network;
import android.net.NetworkCapabilities;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.PermissionRequest;
import android.content.pm.PackageInfo;
import android.content.pm.PackageManager;
import android.content.pm.Signature;
import android.window.OnBackInvokedCallback;
import android.window.OnBackInvokedDispatcher;
import android.os.CancellationSignal;
import androidx.credentials.ClearCredentialStateRequest;
import androidx.credentials.Credential;
import androidx.credentials.CredentialManager;
import androidx.credentials.CredentialManagerCallback;
import androidx.credentials.CustomCredential;
import androidx.credentials.GetCredentialRequest;
import androidx.credentials.GetCredentialResponse;
import androidx.credentials.exceptions.ClearCredentialException;
import androidx.credentials.exceptions.GetCredentialCancellationException;
import androidx.credentials.exceptions.GetCredentialException;
import androidx.credentials.exceptions.NoCredentialException;
import androidx.webkit.WebMessageCompat;
import androidx.webkit.WebViewCompat;
import androidx.webkit.WebViewFeature;
import com.google.firebase.messaging.FirebaseMessaging;
import com.google.android.libraries.identity.googleid.GetSignInWithGoogleOption;
import com.google.android.libraries.identity.googleid.GoogleIdTokenCredential;
import java.security.MessageDigest;
import java.util.Arrays;
import java.util.Collections;
import java.util.HashSet;
import java.util.concurrent.Executor;
import org.json.JSONArray;
import org.json.JSONObject;

public class MainActivity extends Activity {
  static final String URL = Guvenlik.KAYNAK + Guvenlik.YOL + "/";
  static final int NL = 8;
  WebView web;
  ValueCallback<Uri[]> fileCb;
  PermissionRequest camReq;
  long dlId = -1;
  volatile boolean offline = false;
  volatile boolean loading = false;
  ConnectivityManager.NetworkCallback netCb;
  final Handler ui = new Handler(Looper.getMainLooper());
  boolean keepOn = false;
  static final String KEEP_JS = "(function(){try{var b=document.body;return (b&&b.classList.contains('ing'))||(typeof OL!='undefined'&&OL&&OL.on)?1:0}catch(e){return 0}})()";
  final Runnable keepChk = new Runnable() { public void run() {
    if (olu) return;
    web.evaluateJavascript(KEEP_JS, r -> keep("1".equals(r)));
    ui.postDelayed(this, 3000);
  } };

  void keep(boolean on) {
    if (on == keepOn) return;
    keepOn = on;
    if (on) getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); else getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
  }

  void retryOnline() { if (!loading) offline = false; }

  boolean olu = false; // sayfa kapatıldı: web nesnesine artık dokunulmaz
  void kapat() {
    if (olu) return;
    olu = true;
    ui.removeCallbacks(keepChk);
    ViewGroup g = (ViewGroup) web.getParent();
    if (g != null) g.removeView(web);
    web.destroy();
  }

  /** Ana çerçevede şu an oyunun kendi sayfası mı açık? Köprüden gelen hiçbir istek bu denetimden geçmeden işlenmez. */
  boolean guvenli() { return !olu && Guvenlik.oyun(web.getUrl()); }

  /*
   * Oyunla uygulama arasındaki köprü (oyun kodunda window.FetihNative).
   * İstekler WebMessageListener ile gelir: nesne yalnızca https://kulivert.github.io kaynağına verilir, çerçeve (iframe) içinden gelen istek reddedilir.
   * Oyunun kullandığı arayüz sayfa başlamadan eklenen küçük betikle kurulur; oyun kodu eski uygulamadaki gibi FetihNative.x() çağırır.
   *   lv(): kabuk sürümü (Play sürümünde güncelleme kartı çıkmasın diye 1000000)   pv(): Play sürümünün derlendiği oyun sürümü, sitedeki APK'da boş
   *   install(adres), playUpdate(): güncelleme   gsi(istemci, nonce), gsOut(): Google ile giriş ve çıkış; sonuç window.faGsi(durum, değer) ile döner
   *   bld(istek): telefon bildirimleri, bkz. bildirim(); sonuç window.faBld(durum, değer) ile döner
   */
  static final String KOPRU = "FetihKopru";
  static int lv() { return BuildConfig.SELF_UPDATE ? NL : 1000000; }
  static String pv() { return BuildConfig.SELF_UPDATE ? "" : BuildConfig.GAME_V; }

  static String kopruJs() {
    return "(function(){try{var k=window." + KOPRU + ";if(!k||window.top!==window||window.FetihNative)return;"
      + "var g=function(a,b,c){k.postMessage(JSON.stringify([a,b==null?'':String(b),c==null?'':String(c)]))};"
      + "Object.defineProperty(window,'FetihNative',{value:Object.freeze({lv:function(){return " + lv() + "},pv:function(){return " + JSONObject.quote(pv()) + "},"
      + "playUpdate:function(){g('playUpdate')},install:function(u){g('install',u)},gsi:function(c,n){g('gsi',c,n)},gsOut:function(){g('gsOut')},bld:function(x){g('bld',x)}})})}catch(e){}})()";
  }

  void kopruKur() {
    if (WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_LISTENER) && WebViewFeature.isFeatureSupported(WebViewFeature.DOCUMENT_START_SCRIPT)) {
      WebViewCompat.addWebMessageListener(web, KOPRU, Collections.singleton(Guvenlik.KAYNAK), (v, m, kaynak, ana, yanit) -> {
        if (!ana || Guvenlik.bizim(String.valueOf(kaynak)) == null || m.getType() != WebMessageCompat.TYPE_STRING) return;
        try { JSONArray a = new JSONArray(m.getData()); istek(a.getString(0), a.optString(1), a.optString(2)); } catch (Exception e) {}
      });
      WebViewCompat.addDocumentStartJavaScript(web, kopruJs(), Collections.singleton(Guvenlik.KAYNAK));
    } else web.addJavascriptInterface(new EskiKopru(), "FetihNative"); // çok eski WebView: arayüz bütün çerçevelere açık, her istek yine sayfa denetiminden geçer
  }

  void istek(String ad, String a, String b) {
    if (!guvenli()) return;
    switch (ad) {
      case "playUpdate": if (!BuildConfig.SELF_UPDATE) PlayUpdater.start(this); break;
      case "install": if (BuildConfig.SELF_UPDATE) startUpdate(a); break;
      case "gsi": googleSignIn(a, b); break;
      case "gsOut": googleSignOut(); break;
      case "bld": bildirim(a); break;
      default: break;
    }
  }

  class EskiKopru {
    @JavascriptInterface public int lv() { return MainActivity.lv(); }
    @JavascriptInterface public String pv() { return MainActivity.pv(); }
    @JavascriptInterface public void playUpdate() { ui.post(() -> istek("playUpdate", "", "")); }
    @JavascriptInterface public void install(final String url) { ui.post(() -> istek("install", url, "")); }
    @JavascriptInterface public void gsi(final String cid, final String nonce) { ui.post(() -> istek("gsi", cid, nonce)); }
    @JavascriptInterface public void gsOut() { ui.post(() -> istek("gsOut", "", "")); }
    @JavascriptInterface public void bld(final String x) { ui.post(() -> istek("bld", x, "")); }
  }

  boolean gsiBusy = false;
  final Executor uiExec = new Executor() { public void execute(Runnable r) { ui.post(r); } };

  void gsiDone(String st, String v) {
    gsiBusy = false;
    if (!guvenli()) return; // giriş bilgisi yalnızca oyunun kendi sayfasına verilir
    web.evaluateJavascript("window.faGsi&&faGsi(" + JSONObject.quote(st) + "," + JSONObject.quote(v == null ? "" : v) + ")", null);
  }

  void googleSignIn(String cid, String nonce) {
    if (gsiBusy) return;
    if (cid == null || !cid.endsWith(".apps.googleusercontent.com") || nonce == null || nonce.length() < 16 || nonce.length() > 200) { gsiDone("hata", "gecersiz"); return; }
    gsiBusy = true;
    try {
      byte[] d = MessageDigest.getInstance("SHA-256").digest(nonce.getBytes("UTF-8"));
      StringBuilder h = new StringBuilder();
      for (byte x : d) h.append(String.format("%02x", x));
      GetSignInWithGoogleOption opt = new GetSignInWithGoogleOption.Builder(cid).setNonce(h.toString()).build();
      GetCredentialRequest req = new GetCredentialRequest.Builder().addCredentialOption(opt).build();
      CredentialManager.create(this).getCredentialAsync(this, req, new CancellationSignal(), uiExec, new CredentialManagerCallback<GetCredentialResponse, GetCredentialException>() {
        @Override public void onResult(GetCredentialResponse r) {
          try {
            Credential c = r.getCredential();
            if (c instanceof CustomCredential && GoogleIdTokenCredential.TYPE_GOOGLE_ID_TOKEN_CREDENTIAL.equals(c.getType())) gsiDone("ok", GoogleIdTokenCredential.createFrom(c.getData()).getIdToken());
            else gsiDone("hata", "tur");
          } catch (Exception e) { gsiDone("hata", "cozum"); }
        }
        @Override public void onError(GetCredentialException e) {
          if (e instanceof GetCredentialCancellationException) gsiDone("iptal", "");
          else if (e instanceof NoCredentialException) gsiDone("yok", "");
          else gsiDone("hata", String.valueOf(e.getType()));
        }
      });
    } catch (Exception e) { gsiDone("hata", "baslat"); }
  }

  void googleSignOut() {
    try {
      CredentialManager.create(this).clearCredentialStateAsync(new ClearCredentialStateRequest(), new CancellationSignal(), uiExec, new CredentialManagerCallback<Void, ClearCredentialException>() {
        @Override public void onResult(Void v) {}
        @Override public void onError(ClearCredentialException e) {}
      });
    } catch (Exception e) {}
  }

  /*
   * Telefon bildirimleri. Oyunun isteği ve window.faBld(durum, değer) ile dönen yanıt:
   *   "sor": gerekirse Android'in izin penceresini açar   "al": pencere açmadan bakar   -> ok + telefon kimliği | red | hata
   *   "sil": telefon kimliğini iptal eder   -> sil
   *   "ayar": uygulamanın bildirim ayarlarını açar (izin daha önce reddedildiyse Android yeniden sormaz)
   *   "ac": dokunulan bildirimin verisini verir   -> ac + {"tur","oda","kod"}; yoksa yanıt gelmez
   */
  static final int IZIN = 4413;
  String acilan = null; // dokunulan bildirim, oyun isteyene kadar burada durur

  void bldDon(String st, String v) {
    if (!guvenli()) return;
    web.evaluateJavascript("window.faBld&&faBld(" + JSONObject.quote(st) + "," + JSONObject.quote(v == null ? "" : v) + ")", null);
  }

  boolean bldIzin() {
    if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission(android.Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) return false;
    return ((NotificationManager) getSystemService(Context.NOTIFICATION_SERVICE)).areNotificationsEnabled();
  }

  void bildirim(String ne) {
    switch (ne) {
      case "sor":
        if (!bldIzin() && Build.VERSION.SDK_INT >= 33) { requestPermissions(new String[]{android.Manifest.permission.POST_NOTIFICATIONS}, IZIN); break; }
      // fallthrough
      case "al": bldKimlik(); break;
      case "sil":
        try { FirebaseMessaging m = FirebaseMessaging.getInstance(); m.setAutoInitEnabled(false); m.deleteToken(); } catch (Exception e) {}
        bldDon("sil", "");
        break;
      case "ayar":
        try {
          startActivity(Build.VERSION.SDK_INT >= 26 ? new Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS).putExtra(Settings.EXTRA_APP_PACKAGE, getPackageName())
            : new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.parse("package:" + getPackageName())));
        } catch (Exception e) {}
        break;
      case "ac": if (acilan != null) { String v = acilan; acilan = null; bldDon("ac", v); } break;
      default: break;
    }
  }

  void bldKimlik() {
    if (!bldIzin()) { bldDon("red", ""); return; }
    try {
      kanallar();
      FirebaseMessaging m = FirebaseMessaging.getInstance();
      m.setAutoInitEnabled(true);
      m.getToken().addOnCompleteListener(uiExec, t -> { if (t.isSuccessful() && t.getResult() != null) bldDon("ok", t.getResult()); else bldDon("hata", ""); });
    } catch (Exception e) { bldDon("hata", ""); } // Google Play hizmetleri olmayan telefon
  }

  /** Android ayarlarında görünen bildirim türleri; oyuncu her birini ayrı kapatabilir. Adlar değişirse gönderici fonksiyondaki KANAL da değişir. */
  void kanallar() {
    if (Build.VERSION.SDK_INT < 26) return;
    NotificationManager n = (NotificationManager) getSystemService(Context.NOTIFICATION_SERVICE);
    n.createNotificationChannel(new NotificationChannel("davet", "Oyun davetleri", NotificationManager.IMPORTANCE_HIGH));
    n.createNotificationChannel(new NotificationChannel("arkadas", "Arkadaşlık", NotificationManager.IMPORTANCE_DEFAULT));
    n.createNotificationChannel(new NotificationChannel("hatirlatma", "Hatırlatmalar", NotificationManager.IMPORTANCE_DEFAULT));
    n.createNotificationChannel(new NotificationChannel("duyuru", "Duyurular", NotificationManager.IMPORTANCE_DEFAULT));
  }

  /** Bildirime dokunularak açıldıysa verisini saklar. Değerleri oyun da ayrıca denetler. */
  void acilis(Intent i) {
    String t = i == null || (i.getFlags() & Intent.FLAG_ACTIVITY_LAUNCHED_FROM_HISTORY) != 0 ? null : i.getStringExtra("tur");
    if (t == null) return;
    try {
      JSONObject o = new JSONObject();
      for (String k : new String[]{"tur", "oda", "kod"}) { String v = i.getStringExtra(k); if (v != null && v.length() <= 64) o.put(k, v); i.removeExtra(k); }
      acilan = o.toString();
    } catch (Exception e) {}
  }
  @Override protected void onNewIntent(Intent i) { super.onNewIntent(i); acilis(i); if (acilan != null && !olu) bldDon("yeni", ""); }

  void st(final String c) {
    ui.post(new Runnable() { public void run() { if (guvenli()) web.evaluateJavascript("window.faApkSt&&faApkSt('" + c + "')", null); } });
  }

  void startUpdate(String istenen) {
    String url = Guvenlik.apk(istenen);
    if (url == null) return;
    if (Build.VERSION.SDK_INT >= 26 && !getPackageManager().canRequestPackageInstalls()) {
      st("perm");
      try { startActivity(new Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + getPackageName()))); } catch (Exception e) {}
      return;
    }
    try {
      try { new java.io.File(getExternalFilesDir(null), "fetih-update.apk").delete(); } catch (Exception e) {}
      DownloadManager dm = (DownloadManager) getSystemService(Context.DOWNLOAD_SERVICE);
      DownloadManager.Request r = new DownloadManager.Request(Uri.parse(url));
      r.setTitle("Fetih Arenası güncellemesi");
      r.setMimeType("application/vnd.android.package-archive");
      r.setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE);
      r.setDestinationInExternalFilesDir(this, null, "fetih-update.apk");
      dlId = dm.enqueue(r);
      st("dl");
    } catch (Exception e) { st("fail"); }
  }

  /** İnen dosya bu uygulamanın kendisi mi? Paket adı ve imza aynı olmalı. İmza okunamazsa karar Android'in kurulum ekranına kalır (farklı imzayı o da kurmaz). */
  boolean bizimPaket(java.io.File f) {
    try {
      int b = Build.VERSION.SDK_INT >= 28 ? PackageManager.GET_SIGNING_CERTIFICATES : PackageManager.GET_SIGNATURES;
      PackageInfo y = getPackageManager().getPackageArchiveInfo(f.getPath(), b);
      if (y == null || !getPackageName().equals(y.packageName)) return false;
      Signature[] yeni = imza(y), biz = imza(getPackageManager().getPackageInfo(getPackageName(), b));
      return yeni == null || biz == null || new HashSet<>(Arrays.asList(yeni)).equals(new HashSet<>(Arrays.asList(biz)));
    } catch (Exception e) { return false; }
  }
  static Signature[] imza(PackageInfo p) {
    if (Build.VERSION.SDK_INT >= 28) return p.signingInfo == null ? null : p.signingInfo.getApkContentsSigners();
    return p.signatures;
  }

  final BroadcastReceiver dlRcv = new BroadcastReceiver() {
    @Override public void onReceive(Context c, Intent i) {
      long id = i.getLongExtra(DownloadManager.EXTRA_DOWNLOAD_ID, -1);
      if (id < 0 || id != dlId) return;
      DownloadManager dm = (DownloadManager) getSystemService(Context.DOWNLOAD_SERVICE);
      Uri u = dm.getUriForDownloadedFile(id);
      if (u == null || !bizimPaket(new java.io.File(getExternalFilesDir(null), "fetih-update.apk"))) { st("fail"); return; }
      Intent in = new Intent(Intent.ACTION_VIEW);
      in.setDataAndType(u, "application/vnd.android.package-archive");
      in.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION | Intent.FLAG_ACTIVITY_NEW_TASK);
      try { startActivity(in); } catch (Exception e) { st("fail"); }
    }
  };

  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    if (b == null) acilis(getIntent());
    web = new WebView(this);
    web.setBackgroundColor(Color.parseColor("#0b1a3c"));
    setContentView(web);
    WebSettings s = web.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setDatabaseEnabled(true);
    s.setMediaPlaybackRequiresUserGesture(false);
    s.setAllowFileAccess(false);
    s.setCacheMode(WebSettings.LOAD_DEFAULT);
    s.setUserAgentString(s.getUserAgentString() + " FetihApp/1");
    kopruKur();
    if (BuildConfig.SELF_UPDATE) {
      IntentFilter dlf = new IntentFilter(DownloadManager.ACTION_DOWNLOAD_COMPLETE);
      if (Build.VERSION.SDK_INT >= 33) registerReceiver(dlRcv, dlf, Context.RECEIVER_EXPORTED); else registerReceiver(dlRcv, dlf);
    }
    // Android 16 hedefinde onBackPressed çağrılmaz; geri hareketi bu geri çağrıyla yakalanır.
    if (Build.VERSION.SDK_INT >= 33) getOnBackInvokedDispatcher().registerOnBackInvokedCallback(OnBackInvokedDispatcher.PRIORITY_DEFAULT, new OnBackInvokedCallback() { public void onBackInvoked() { back(); } });
    web.setWebChromeClient(new WebChromeClient() {
      @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) {
        if (fileCb != null) { try { fileCb.onReceiveValue(null); } catch (Exception e) {} }
        fileCb = cb;
        try { startActivityForResult(p.createIntent(), 4411); }
        catch (Exception e) { fileCb = null; return false; }
        return true;
      }
      @Override public void onPermissionRequest(final PermissionRequest r) {
        runOnUiThread(new Runnable() { public void run() {
          boolean cam = false;
          for (String x : r.getResources()) if (PermissionRequest.RESOURCE_VIDEO_CAPTURE.equals(x)) cam = true;
          // Kamera yalnızca oyunun kendi sayfasına açılır; başka kaynak ve başka izin reddedilir.
          if (!cam || Guvenlik.bizim(String.valueOf(r.getOrigin())) == null || !guvenli()) { r.deny(); return; }
          if (Build.VERSION.SDK_INT < 23 || checkSelfPermission(android.Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED) {
            r.grant(new String[]{PermissionRequest.RESOURCE_VIDEO_CAPTURE});
          } else {
            camReq = r;
            requestPermissions(new String[]{android.Manifest.permission.CAMERA}, 4412);
          }
        } });
      }
      @Override public void onPermissionRequestCanceled(PermissionRequest r) { if (camReq == r) camReq = null; }
    });
    web.setWebViewClient(new WebViewClient() {
      // Play sürümü: internet varsa oyun siteden açılır (güncellemeler anında gelir). İnternet yoksa ya da site açılmazsa
      // uygulamanın içindeki kopya (assets/web) kullanılır. version.json ve sw.js her zaman siteden okunur.
      @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
        if (!BuildConfig.BUNDLED || !"GET".equals(r.getMethod())) return null;
        if (!offline && online()) return null;
        if (!Guvenlik.oyun(r.getUrl().toString())) return null;
        String f = r.getUrl().getPath().substring(Guvenlik.YOL.length());
        if (f.startsWith("/")) f = f.substring(1);
        if (f.isEmpty()) f = "index.html";
        if (f.contains("..") || f.equals("version.json") || f.equals("sw.js")) return null;
        try {
          java.io.InputStream in = getAssets().open("web/" + f);
          return new WebResourceResponse(mime(f), "utf-8", in);
        } catch (Exception e) { return null; }
      }
      @Override public void onPageStarted(WebView v, String url, android.graphics.Bitmap f) { loading = true; }
      @Override public void onPageFinished(WebView v, String url) { loading = false; }
      @Override public void onReceivedError(WebView v, WebResourceRequest r, WebResourceError e) {
        // İnternet var görünüp site açılmazsa bir kez yerel kopyayla yeniden dene.
        if (BuildConfig.BUNDLED && r.isForMainFrame() && !offline) { offline = true; v.reload(); }
      }
      @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
        String u = r.getUrl().toString();
        if (Guvenlik.oyun(u)) return false;
        // Başka adres uygulamanın içinde açılmaz. https ve e-posta bağlantısı telefonun kendi uygulamasında açılır (çerçeve içinden yalnızca dokunuşla); intent:, file: gibi adresler yok sayılır.
        if (Guvenlik.disari(u) && (r.isForMainFrame() || r.hasGesture())) {
          try { startActivity(new Intent(Intent.ACTION_VIEW, r.getUrl()).addCategory(Intent.CATEGORY_BROWSABLE)); } catch (Exception e) {}
        }
        return true;
      }
      // Sistem bellek için sayfanın işlemini kapatırsa (çoğunlukla uygulama arkadayken) uygulama çökmesin: sayfa yeniden kurulur.
      @Override public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) {
        if (v == web && !olu) { kapat(); if (!isFinishing()) recreate(); }
        return true;
      }
    });
    if (BuildConfig.BUNDLED) {
      try {
        netCb = new ConnectivityManager.NetworkCallback() { @Override public void onAvailable(Network n) { retryOnline(); } };
        ((ConnectivityManager) getSystemService(Context.CONNECTIVITY_SERVICE)).registerDefaultNetworkCallback(netCb);
      } catch (Exception e) { netCb = null; }
    }
    if (b == null || web.restoreState(b) == null) web.loadUrl(URL);
    immersive();
  }

  boolean online() {
    try {
      ConnectivityManager cm = (ConnectivityManager) getSystemService(Context.CONNECTIVITY_SERVICE);
      Network n = cm.getActiveNetwork();
      if (n == null) return false;
      NetworkCapabilities c = cm.getNetworkCapabilities(n);
      return c != null && c.hasCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET);
    } catch (Exception e) { return true; }
  }

  static String mime(String f) {
    String x = f.substring(f.lastIndexOf('.') + 1).toLowerCase();
    switch (x) {
      case "html": return "text/html";
      case "js": return "application/javascript";
      case "css": return "text/css";
      case "json": return "application/json";
      case "webmanifest": return "application/manifest+json";
      case "png": return "image/png";
      case "webp": return "image/webp";
      case "svg": return "image/svg+xml";
      case "ico": return "image/x-icon";
      case "mp3": return "audio/mpeg";
      case "txt": return "text/plain";
      default: return "application/octet-stream";
    }
  }

  void immersive() {
    Window w = getWindow();
    if (Build.VERSION.SDK_INT >= 30) {
      w.setDecorFitsSystemWindows(false);
      WindowInsetsController c = w.getInsetsController();
      if (c != null) {
        c.hide(WindowInsets.Type.statusBars() | WindowInsets.Type.navigationBars());
        c.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
      }
    } else {
      w.getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN
        | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
        | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN);
    }
  }

  @Override protected void onActivityResult(int rq, int rs, Intent d) {
    if (rq == 4411) {
      if (fileCb != null) { fileCb.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(rs, d)); fileCb = null; }
      return;
    }
    super.onActivityResult(rq, rs, d);
  }
  @Override public void onRequestPermissionsResult(int rq, String[] ps, int[] gr) {
    if (rq == 4412 && camReq != null) {
      if (gr.length > 0 && gr[0] == PackageManager.PERMISSION_GRANTED) camReq.grant(new String[]{PermissionRequest.RESOURCE_VIDEO_CAPTURE}); else camReq.deny();
      camReq = null;
      return;
    }
    if (rq == IZIN) { bldKimlik(); return; }
    super.onRequestPermissionsResult(rq, ps, gr);
  }

  @Override public void onWindowFocusChanged(boolean f) { super.onWindowFocusChanged(f); if (f) immersive(); }
  @Override protected void onSaveInstanceState(Bundle o) { super.onSaveInstanceState(o); if (!olu) web.saveState(o); }
  @Override protected void onDestroy() {
    ui.removeCallbacks(keepChk);
    try { unregisterReceiver(dlRcv); } catch (Exception e) {}
    if (netCb != null) { try { ((ConnectivityManager) getSystemService(Context.CONNECTIVITY_SERVICE)).unregisterNetworkCallback(netCb); } catch (Exception e) {} }
    kapat(); // kapatılmayan sayfa bellekte kalır ve arkada çalışmayı sürdürür
    super.onDestroy();
  }
  @Override protected void onPause() { ui.removeCallbacks(keepChk); super.onPause(); if (!olu) web.onPause(); }
  @Override protected void onResume() { super.onResume(); if (olu) return; web.onResume(); retryOnline(); ui.removeCallbacks(keepChk); ui.post(keepChk); if (!BuildConfig.SELF_UPDATE) PlayUpdater.resume(this); }
  @Override public void onBackPressed() { back(); }
  void back() {
    if (olu) return;
    web.evaluateJavascript("(function(){try{var b=document.querySelector('.bkb,.jbk,#bk');if(b&&b.offsetParent!==null){b.click();return 1}var c=document.querySelector('.cfm .sk');if(c){c.click();return 1}}catch(e){}return 0})()", r -> {
      if (!"1".equals(r)) moveTaskToBack(true);
    });
  }
}
