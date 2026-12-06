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
import android.provider.Settings;
import android.view.View;
import android.view.Window;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import android.webkit.JavascriptInterface;

public class MainActivity extends Activity {
  static final String URL = "https://kulivert.github.io/fetih-arenasi/";
  static final String HOST = "kulivert.github.io";
  static final int NL = 2;
  WebView web;
  long dlId = -1;

  class Bridge {
    @JavascriptInterface public int lv() { return NL; }
    @JavascriptInterface public void install(final String url) { runOnUiThread(new Runnable() { public void run() { startUpdate(url); } }); }
  }

  void st(final String c) {
    web.post(new Runnable() { public void run() { web.evaluateJavascript("window.faApkSt&&faApkSt('" + c + "')", null); } });
  }

  void startUpdate(String url) {
    if (url == null || !url.startsWith("https://" + HOST + "/")) return;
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
    getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    web = new WebView(this);
    web.setBackgroundColor(Color.parseColor("#103b5c"));
    setContentView(web);
    WebSettings s = web.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setDatabaseEnabled(true);
    s.setMediaPlaybackRequiresUserGesture(false);
    s.setCacheMode(WebSettings.LOAD_DEFAULT);
    s.setUserAgentString(s.getUserAgentString() + " FetihApp/1");
    web.addJavascriptInterface(new Bridge(), "FetihNative");
    IntentFilter dlf = new IntentFilter(DownloadManager.ACTION_DOWNLOAD_COMPLETE);
    if (Build.VERSION.SDK_INT >= 33) registerReceiver(dlRcv, dlf, Context.RECEIVER_EXPORTED); else registerReceiver(dlRcv, dlf);
    web.setWebChromeClient(new WebChromeClient());
    web.setWebViewClient(new WebViewClient() {
      @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
        Uri u = r.getUrl();
        if (HOST.equals(u.getHost()) && u.getPath() != null && u.getPath().startsWith("/fetih-arenasi")) return false;
        try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception e) {}
        return true;
      }
    });
    if (b != null) web.restoreState(b); else web.loadUrl(URL);
    immersive();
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

  @Override public void onWindowFocusChanged(boolean f) { super.onWindowFocusChanged(f); if (f) immersive(); }
  @Override protected void onSaveInstanceState(Bundle o) { super.onSaveInstanceState(o); web.saveState(o); }
  @Override protected void onDestroy() { try { unregisterReceiver(dlRcv); } catch (Exception e) {} super.onDestroy(); }
  @Override protected void onPause() { super.onPause(); web.onPause(); }
  @Override protected void onResume() { super.onResume(); web.onResume(); }
  @Override public void onBackPressed() {
    web.evaluateJavascript("(function(){try{var b=document.querySelector('.bkb,.jbk,#bk');if(b&&b.offsetParent!==null){b.click();return 1}var c=document.querySelector('.cfm .sk');if(c){c.click();return 1}}catch(e){}return 0})()", r -> {
      if (!"1".equals(r)) moveTaskToBack(true);
    });
  }
}
