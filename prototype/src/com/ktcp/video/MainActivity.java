package com.ktcp.video;

import android.app.Activity;
import android.os.Bundle;
import android.view.KeyEvent;
import android.view.View;
import android.widget.TextView;
import android.graphics.Color;
import android.widget.FrameLayout;
import android.util.TypedValue;
import android.view.Gravity;

/**
 * Prototype: verify that a self-built APK with package name "com.ktcp.video"
 * (a whitelisted boot-source package that is NOT installed on the device)
 * can be installed, launched, and receives D-pad key events on the projector.
 *
 * 包名故意选白名单里一个"未安装"的条目，验证白名单机制能否被利用。
 */
public class MainActivity extends Activity {

    private TextView status;
    private int keyCount = 0;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        FrameLayout root = new FrameLayout(this);
        root.setBackgroundColor(Color.BLACK);

        status = new TextView(this);
        status.setText("PROTOTYPE OK\n\npackage: com.ktcp.video\n\nPress any D-pad key");
        status.setTextColor(Color.WHITE);
        status.setTextSize(TypedValue.COMPLEX_UNIT_SP, 42);
        status.setGravity(Gravity.CENTER);
        status.setPadding(80, 80, 80, 80);

        FrameLayout.LayoutParams lp = new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT,
                FrameLayout.LayoutParams.MATCH_PARENT);
        root.addView(status, lp);
        setContentView(root);

        // Keep screen on while testing
        getWindow().addFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    }

    @Override
    public boolean onKeyDown(int keyCode, KeyEvent event) {
        keyCount++;
        status.setText("KEY RECEIVED\n\nkeyCode: " + keyCode
                + "\ntotal keys: " + keyCount
                + "\n\nPress BACK to exit");
        // BACK exits normally
        if (keyCode == KeyEvent.KEYCODE_BACK) {
            finish();
            return true;
        }
        return true;
    }
}
