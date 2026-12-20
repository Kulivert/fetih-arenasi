package com.kulivert.fetiharenasi;

import android.app.Activity;
import android.app.DownloadManager;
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
import android.view.Window;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebResourceError;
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
import android.content.pm.PackageManager;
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
import com.google.android.libraries.identity.googleid.GetSignInWithGoogleOption;
import com.google.android.libraries.identity.googleid.GoogleIdTokenCredential;
import java.security.MessageDigest;
import java.util.concurrent.Executor;
import org.json.JSONObject;

public class MainActivity extends Activity {
  static final String URL = "https://kulivert.github.io/fetih-arenasi/";
  static final String HOST = "kulivert.github.io";
  static final int NL = 6;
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
    web.evaluateJavascript(KEEP_JS, r -> keep("1".equals(r)));
    ui.postDelayed(this, 3000);
  } };

  void keep(boolean on) {
    if (on == keepOn) return;
    keepOn = on;
    if (on) getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); else getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
  }

  void retryOnline() { if (!loading) offline = false; }

  class Bridge {
    // Play sürümünde kabuk güncellemesi Play'den gelir: oyun güncelleme kartını hiç göstermez.
    @JavascriptInterface public int lv() { return BuildConfig.SELF_UPDATE ? NL : 1000000; }
    // Play sürümünde uygulamanın derlendiği oyun sürümü (örn. "5.07"); sitedeki APK'da boş.
    @JavascriptInterface public String pv() { return BuildConfig.SELF_UPDATE ? "" : BuildConfig.GAME_V; }
    @JavascriptInterface public void playUpdate() { if (BuildConfig.SELF_UPDATE) return; runOnUiThread(new Runnable() { public void run() { PlayUpdater.start(MainActivity.this); } }); }
    @JavascriptInterface public void install(final String url) { if (!BuildConfig.SELF_UPDATE) return; runOnUiThread(new Runnable() { public void run() { startUpdate(url); } }); }
    // Google ile giriş: telefondaki Google hesap penceresi açılır, sonuç window.faGsi(durum, değer) ile oyuna döner.
    // cid: web istemci kimliği (oyun kodundan gelir), nonce: ham nonce (burada SHA-256 ile özetlenip Google'a verilir).
    @JavascriptInterface public void gsi(final String cid, final String nonce) { runOnUiThread(new Runnable() { public void run() { googleSignIn(cid, nonce); } }); }
    // Çıkışta telefondaki "son kullanılan Google hesabı" bilgisini siler; sonraki girişte hesap seçme penceresi yine çıkar.
    @JavascriptInterface public void gsOut() { runOnUiThread(new Runnable() { public void run() { googleSignOut(); } }); }
  }

  boolean gsiBusy = false;
  final Executor uiExec = new Executor() { public void execute(Runnable r) { ui.post(r); } };

  void gsiDone(String st, String v) {
    gsiBusy = false;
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

  void st(final String c) {
    web.post(new Runnable() { public void run() { web.evaluateJavascript("window.faApkSt&&faApkSt('" + c + "')", null); } });
  }

  void startUpdate(String url) {
    if (url == null || !url.startsWith(URL)) return;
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

  final BroadcastReceiver dlRcv = new BroadcastReceiver() {
    @Override public void onReceive(Context c, Intent i) {
      long id = i.getLongExtra(DownloadManager.EXTRA_DOWNLOAD_ID, -1);
      if (id < 0 || id != dlId) return;
      DownloadManager dm = (DownloadManager) getSystemService(Context.DOWNLOAD_SERVICE);
      Uri u = dm.getUriForDownloadedFile(id);
      if (u == null) { st("fail"); return; }
      Intent in = new Intent(Intent.ACTION_VIEW);
      in.setDataAndType(u, "application/vnd.android.package-archive");
      in.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION | Intent.FLAG_ACTIVITY_NEW_TASK);
      try { startActivity(in); } catch (Exception e) { st("fail"); }
    }
  };

  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    web = new WebView(this);
    web.setBackgroundColor(Color.parseColor("#103b5c"));
    setContentView(web);
    WebSettings s = web.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setDatabaseEnabled(true);
    s.setMediaPlaybackRequiresUserGesture(false);
    s.setAllowFileAccess(false);
    s.setCacheMode(WebSettings.LOAD_DEFAULT);
    s.setUserAgentString(s.getUserAgentString() + " FetihApp/1");
    web.addJavascriptInterface(new Bridge(), "FetihNative");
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
          if (!cam) { r.deny(); return; }
          if (Build.VERSION.SDK_INT < 23 || checkSelfPermission(android.Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED) {
            r.grant(new String[]{PermissionRequest.RESOURCE_VIDEO_CAPTURE});
          } else {
            camReq = r;
            requestPermissions(new String[]{android.Manifest.permission.CAMERA}, 4412);
          }
        } });
      }
    });
    web.setWebViewClient(new WebViewClient() {
      // Play sürümü: internet varsa oyun siteden açılır (güncellemeler anında gelir). İnternet yoksa ya da site açılmazsa
      // uygulamanın içindeki kopya (assets/web) kullanılır. version.json ve sw.js her zaman siteden okunur.
      @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
        if (!BuildConfig.BUNDLED || !"GET".equals(r.getMethod())) return null;
        if (!offline && online()) return null;
        Uri u = r.getUrl();
        String p = u.getPath();
        if (!HOST.equals(u.getHost()) || p == null || !(p.equals("/fetih-arenasi") || p.startsWith("/fetih-arenasi/"))) return null;
        String f = p.substring("/fetih-arenasi".length());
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
        Uri u = r.getUrl();
        if (HOST.equals(u.getHost()) && u.getPath() != null && u.getPath().startsWith("/fetih-arenasi")) return false;
        try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception e) {}
        return true;
      }
    });
    if (BuildConfig.BUNDLED) {
      try {
        netCb = new ConnectivityManager.NetworkCallback() { @Override public void onAvailable(Network n) { retryOnline(); } };
        ((ConnectivityManager) getSystemService(Context.CONNECTIVITY_SERVICE)).registerDefaultNetworkCallback(netCb);
      } catch (Exception e) { netCb = null; }
    }
    if (b != null) web.restoreState(b); else web.loadUrl(URL);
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
    super.onRequestPermissionsResult(rq, ps, gr);
  }

  @Override public void onWindowFocusChanged(boolean f) { super.onWindowFocusChanged(f); if (f) immersive(); }
  @Override protected void onSaveInstanceState(Bundle o) { super.onSaveInstanceState(o); web.saveState(o); }
  @Override protected void onDestroy() {
    ui.removeCallbacks(keepChk);
    try { unregisterReceiver(dlRcv); } catch (Exception e) {}
    if (netCb != null) { try { ((ConnectivityManager) getSystemService(Context.CONNECTIVITY_SERVICE)).unregisterNetworkCallback(netCb); } catch (Exception e) {} }
    super.onDestroy();
  }
  @Override protected void onPause() { ui.removeCallbacks(keepChk); super.onPause(); web.onPause(); }
  @Override protected void onResume() { super.onResume(); web.onResume(); retryOnline(); ui.removeCallbacks(keepChk); ui.post(keepChk); if (!BuildConfig.SELF_UPDATE) PlayUpdater.resume(this); }
  @Override public void onBackPressed() { back(); }
  void back() {
    web.evaluateJavascript("(function(){try{var b=document.querySelector('.bkb,.jbk,#bk');if(b&&b.offsetParent!==null){b.click();return 1}var c=document.querySelector('.cfm .sk');if(c){c.click();return 1}}catch(e){}return 0})()", r -> {
      if (!"1".equals(r)) moveTaskToBack(true);
    });
  }
}
