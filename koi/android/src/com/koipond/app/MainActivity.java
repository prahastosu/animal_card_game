package com.koipond.app;

import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.ValueCallback;
import android.webkit.WebView;
import android.webkit.WebViewClient;

/** Shows the game page full screen. The page is packed inside the app. */
public class MainActivity extends Activity {
    private WebView web;

    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        // Fill the screen around the front camera too. The build tools predate this setting (Android 9), so set it by name.
        try {
            WindowManager.LayoutParams p = getWindow().getAttributes();
            WindowManager.LayoutParams.class.getField("layoutInDisplayCutoutMode").setInt(p, 1); // short edges
            getWindow().setAttributes(p);
        } catch (ReflectiveOperationException e) { /* older Android: nothing to fill */ }
        web = new WebView(this);
        web.setBackgroundColor(0xffdfe9ec);
        web.getSettings().setJavaScriptEnabled(true);
        web.getSettings().setDomStorageEnabled(true); // the koi are saved here
        web.getSettings().setTextZoom(100);
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, String url) { return true; } // never leave the game
        });
        setContentView(web);
        web.loadUrl("file:///android_asset/index.html");
    }

    @Override public void onWindowFocusChanged(boolean focus) {
        super.onWindowFocusChanged(focus);
        if (focus) web.setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION);
    }

    /** Back presses the game's own Back (which asks twice before losing a painting) or Put back button if one is showing. */
    @Override public void onBackPressed() {
        web.evaluateJavascript("(function(){var i,b=[document.getElementById('back'),document.getElementById('release')];for(i=0;i<2;i++)if(b[i]&&b[i].offsetParent){b[i].click();return 1}return 0})()", new ValueCallback<String>() {
            @Override public void onReceiveValue(String used) { if (!"1".equals(used)) moveTaskToBack(true); }
        });
    }

    @Override protected void onPause() { super.onPause(); web.onPause(); }
    @Override protected void onResume() { super.onResume(); web.onResume(); }
    @Override protected void onDestroy() { web.destroy(); super.onDestroy(); }
}
