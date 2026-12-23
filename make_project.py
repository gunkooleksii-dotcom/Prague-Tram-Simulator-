#!/usr/bin/env python3
# Генератор Android-проекта «Трамвай 17 · Прага».
# Берёт index.html, three.min.js, GLTFLoader.js из этой же папки и создаёт папку PragueTram17/
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "PragueTram17")
APP = os.path.join(ROOT, "app", "src", "main")

def w(path, text):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

for name in ("index.html", "three.min.js", "GLTFLoader.js"):
    src = os.path.join(HERE, name)
    if not os.path.exists(src):
        sys.exit("Не найден файл: " + name)
shutil.rmtree(ROOT, ignore_errors=True)

w("settings.gradle", """pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "PragueTram17"
include(":app")
""")

w("build.gradle", """plugins {
    id 'com.android.application' version '8.2.2' apply false
}
""")

w("gradle.properties", """org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=false
android.nonTransitiveRClass=true
""")

w("app/build.gradle", """plugins {
    id 'com.android.application'
}

android {
    namespace 'cz.praha.tram17'
    compileSdk 34

    defaultConfig {
        applicationId 'cz.praha.tram17'
        minSdk 26
        targetSdk 34
        versionCode 1
        versionName '1.0'
    }

    buildTypes {
        release {
            minifyEnabled false
        }
    }

    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }
}
""")

w("app/src/main/AndroidManifest.xml", """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:label="@string/app_name"
        android:hardwareAccelerated="true"
        android:theme="@style/AppTheme">

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:launchMode="singleTask"
            android:screenOrientation="sensorLandscape"
            android:configChanges="orientation|screenSize|smallestScreenSize|screenLayout|keyboardHidden|keyboard|navigation|uiMode|density">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
""")

w("app/src/main/res/values/strings.xml", """<resources>
    <string name="app_name">Трамвай 17 Прага</string>
</resources>
""")
w("app/src/main/res/values/colors.xml", """<resources>
    <color name="ic_bg">#B71C1C</color>
</resources>
""")
w("app/src/main/res/values/styles.xml", """<resources>
    <style name="AppTheme" parent="android:Theme.Material.NoActionBar">
        <item name="android:windowFullscreen">true</item>
        <item name="android:windowBackground">@android:color/black</item>
        <item name="android:statusBarColor">@android:color/black</item>
        <item name="android:navigationBarColor">@android:color/black</item>
    </style>
</resources>
""")
w("app/src/main/res/values-v28/styles.xml", """<resources>
    <style name="AppTheme" parent="android:Theme.Material.NoActionBar">
        <item name="android:windowFullscreen">true</item>
        <item name="android:windowBackground">@android:color/black</item>
        <item name="android:statusBarColor">@android:color/black</item>
        <item name="android:navigationBarColor">@android:color/black</item>
        <item name="android:windowLayoutInDisplayCutoutMode">shortEdges</item>
    </style>
</resources>
""")

icon = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_bg" />
    <foreground android:drawable="@drawable/ic_fg" />
</adaptive-icon>
"""
w("app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml", icon)
w("app/src/main/res/mipmap-anydpi-v26/ic_launcher_round.xml", icon)
w("app/src/main/res/drawable/ic_fg.xml", """<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M30,40 L78,40 Q82,40 82,44 L82,70 Q82,74 78,74 L30,74 Q26,74 26,70 L26,44 Q26,40 30,40 Z" />
    <path
        android:fillColor="#37474F"
        android:pathData="M32,46 L46,46 L46,58 L32,58 Z M50,46 L64,46 L64,58 L50,58 Z M68,46 L78,46 L78,58 L68,58 Z" />
    <path
        android:fillColor="#C62828"
        android:pathData="M26,63 L82,63 L82,67 L26,67 Z" />
    <path
        android:strokeColor="#FFFFFF"
        android:strokeWidth="2"
        android:pathData="M54,40 L48,32 L60,32 M44,32 L68,32" />
    <path
        android:fillColor="#263238"
        android:pathData="M32,76 m-4,0 a4,4 0 1 0 8,0 a4,4 0 1 0 -8,0 M76,76 m-4,0 a4,4 0 1 0 8,0 a4,4 0 1 0 -8,0" />
</vector>
""")

w("app/src/main/java/cz/praha/tram17/MainActivity.java", """package cz.praha.tram17;

import android.app.Activity;
import android.graphics.Color;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

public class MainActivity extends Activity {

    private WebView web;
    private long lastBack = 0;

    private static final String ESC_JS =
        "window.dispatchEvent(new KeyboardEvent('keydown',{code:'Escape'}))";
    private static final String BACK_JS =
        "(function(){var m=document.getElementById('menu');" +
        "if(m&&m.classList.contains('hide')){" + ESC_JS + ";return 'game';}" +
        "return 'menu';})()";

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams lp = getWindow().getAttributes();
            lp.layoutInDisplayCutoutMode =
                WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(lp);
        }

        web = new WebView(this);
        web.setBackgroundColor(Color.BLACK);
        setContentView(web);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setCacheMode(WebSettings.LOAD_DEFAULT);
        s.setTextZoom(100);

        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setLongClickable(false);
        web.setHapticFeedbackEnabled(false);
        web.setOnLongClickListener(new View.OnLongClickListener() {
            @Override
            public boolean onLongClick(View v) {
                return true;
            }
        });

        web.addJavascriptInterface(new Bridge(), "Android");
        web.setWebChromeClient(new WebChromeClient());
        web.setWebViewClient(new WebViewClient());
        web.loadUrl("file:///android_asset/index.html");
    }

    public class Bridge {
        @JavascriptInterface
        public void exit() {
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    finish();
                }
            });
        }
    }

    private void hideUi() {
        if (Build.VERSION.SDK_INT >= 30) {
            getWindow().setDecorFitsSystemWindows(false);
            WindowInsetsController c = getWindow().getInsetsController();
            if (c != null) {
                c.hide(WindowInsets.Type.systemBars());
                c.setSystemBarsBehavior(
                    WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
            }
        } else {
            getWindow().getDecorView().setSystemUiVisibility(
                View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
                | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
                | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                | View.SYSTEM_UI_FLAG_FULLSCREEN
                | View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY);
        }
    }

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) hideUi();
    }

    @Override
    @SuppressWarnings("deprecation")
    public void onBackPressed() {
        web.evaluateJavascript(BACK_JS, new android.webkit.ValueCallback<String>() {
            @Override
            public void onReceiveValue(String v) {
                if (v != null && v.contains("menu")) {
                    long now = System.currentTimeMillis();
                    if (now - lastBack < 2000) {
                        finish();
                    } else {
                        lastBack = now;
                        Toast.makeText(MainActivity.this,
                            "Нажмите «Назад» ещё раз, чтобы выйти",
                            Toast.LENGTH_SHORT).show();
                    }
                }
            }
        });
    }

    @Override
    protected void onPause() {
        // при сворачивании игра сама встаёт на паузу (меню «Продолжить»)
        web.evaluateJavascript(ESC_JS, null);
        web.onPause();
        super.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        web.onResume();
    }

    @Override
    protected void onDestroy() {
        web.destroy();
        super.onDestroy();
    }
}
""")

for name in ("index.html", "three.min.js", "GLTFLoader.js"):
    p = os.path.join(APP, "assets", name)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    shutil.copy(os.path.join(HERE, name), p)

print("Готово: проект создан в", ROOT)
