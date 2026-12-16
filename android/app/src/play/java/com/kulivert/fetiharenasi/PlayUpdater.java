package com.kulivert.fetiharenasi;

import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import com.google.android.play.core.appupdate.AppUpdateManager;
import com.google.android.play.core.appupdate.AppUpdateManagerFactory;
import com.google.android.play.core.appupdate.AppUpdateOptions;
import com.google.android.play.core.install.model.AppUpdateType;
import com.google.android.play.core.install.model.UpdateAvailability;

// Büyük güncellemelerde Google Play'in tam ekran güncelleme penceresini açar.
class PlayUpdater {
  static final int RQ = 4413;

  static void start(final Activity a) {
    try {
      final AppUpdateManager m = AppUpdateManagerFactory.create(a);
      m.getAppUpdateInfo().addOnSuccessListener(info -> {
        try {
          if (info.updateAvailability() == UpdateAvailability.UPDATE_AVAILABLE && info.isUpdateTypeAllowed(AppUpdateType.IMMEDIATE)) {
            m.startUpdateFlowForResult(info, a, AppUpdateOptions.newBuilder(AppUpdateType.IMMEDIATE).build(), RQ);
          } else store(a);
        } catch (Exception e) { store(a); }
      }).addOnFailureListener(e -> store(a));
    } catch (Exception e) { store(a); }
  }

  // Yarıda kalan güncelleme varsa uygulama öne gelince devam ettirir.
  static void resume(final Activity a) {
    try {
      final AppUpdateManager m = AppUpdateManagerFactory.create(a);
      m.getAppUpdateInfo().addOnSuccessListener(info -> {
        try {
          if (info.updateAvailability() == UpdateAvailability.DEVELOPER_TRIGGERED_UPDATE_IN_PROGRESS) {
            m.startUpdateFlowForResult(info, a, AppUpdateOptions.newBuilder(AppUpdateType.IMMEDIATE).build(), RQ);
          }
        } catch (Exception e) {}
      });
    } catch (Exception e) {}
  }

  // Güncelleme penceresi açılamazsa Play Store'daki uygulama sayfasına gider.
  static void store(Activity a) {
    try { a.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse("market://details?id=" + a.getPackageName()))); }
    catch (Exception e) {
      try { a.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse("https://play.google.com/store/apps/details?id=" + a.getPackageName()))); }
      catch (Exception x) {}
    }
  }
}
