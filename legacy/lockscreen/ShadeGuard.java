package umi.lockscreen;

import android.app.ActivityManager;
import android.app.StatusBarManager;
import android.app.trust.ITrustManager;
import android.content.AttributionSource;
import android.content.IContentProvider;
import android.os.Binder;
import android.os.Bundle;
import android.os.Handler;
import android.os.IBinder;
import android.os.Looper;
import android.os.Process;
import android.os.RemoteException;
import android.os.ServiceManager;
import android.os.UserHandle;
import android.provider.Settings;
import android.util.Log;
import android.view.IWindowManager;
import com.android.internal.policy.IKeyguardLockedStateListener;
import com.android.internal.statusbar.IStatusBarService;

public final class ShadeGuard {
    private static final String TAG = "UmiLockscreenShade";
    private static final String MODULE = "umi_lockscreen_shade_guard";
    // PixelOS already exposes this switch at Settings > Display > Lock screen.
    // Its label is “使用裝置控制功能” in the current Taiwanese build.
    static final String PREFERENCE = Settings.Secure.LOCKSCREEN_SHOW_CONTROLS;
    private final IBinder token = new Binder();
    private static final int SYSTEM_USER = UserHandle.USER_SYSTEM;
    private final IBinder settingsToken = new Binder();
    private final IWindowManager window = IWindowManager.Stub.asInterface(
            ServiceManager.waitForService("window"));
    private final ITrustManager trust = ITrustManager.Stub.asInterface(
            ServiceManager.waitForService("trust"));
    private final IStatusBarService statusBar = IStatusBarService.Stub.asInterface(
            ServiceManager.waitForService("statusbar"));
    private int user = -1;
    private boolean blocked;

    private void setBlocked(int targetUser, boolean block) throws RemoteException {
        statusBar.disable2ForUser(block ? StatusBarManager.DISABLE2_NOTIFICATION_SHADE
                | StatusBarManager.DISABLE2_QUICK_SETTINGS : StatusBarManager.DISABLE2_NONE,
                token, MODULE, targetUser);
        statusBar.disableForUser(block ? StatusBarManager.DISABLE_EXPAND
                : StatusBarManager.DISABLE_NONE, token, MODULE, targetUser);
    }

    private synchronized void refresh() throws RemoteException {
        int currentUser = ActivityManager.getCurrentUser();
        boolean shouldBlock = window.isKeyguardLocked()
                && trust.isDeviceSecure(currentUser, 0)
                && isEnabled(currentUser);
        if (user == currentUser && blocked == shouldBlock) {
            return;
        }
        setBlocked(currentUser, shouldBlock);
        if (user != -1 && user != currentUser && blocked) {
            setBlocked(user, false);
        }
        user = currentUser;
        blocked = shouldBlock;
        Log.i(TAG, shouldBlock ? "Locked shade" : "Restored shade");
    }

    private boolean isEnabled(int currentUser) throws RemoteException {
        var activityManager = ActivityManager.getService();
        var holder = activityManager.getContentProviderExternal(
                Settings.AUTHORITY, SYSTEM_USER, settingsToken, MODULE);
        if (holder == null || holder.provider == null) {
            return true;
        }
        try {
            IContentProvider provider = holder.provider;
            Bundle args = new Bundle();
            args.putInt(Settings.CALL_METHOD_USER_KEY, currentUser);
            var caller = new AttributionSource(Process.myUid(), "root", null);
            Bundle setting = provider.call(caller, Settings.AUTHORITY,
                    Settings.CALL_METHOD_GET_SECURE, PREFERENCE, args);
            return setting == null || !"0".equals(setting.getString(Settings.NameValueTable.VALUE));
        } finally {
            activityManager.removeContentProviderExternalAsUser(
                    Settings.AUTHORITY, settingsToken, SYSTEM_USER);
        }
    }

    public static void main(String[] args) throws Exception {
        Looper.prepareMainLooper();
        Handler handler = new Handler(Looper.myLooper());
        ShadeGuard guard = new ShadeGuard();
        try {
            guard.window.addKeyguardLockedStateListener(new IKeyguardLockedStateListener.Stub() {
                @Override
                public void onKeyguardLockedStateChanged(boolean locked) {
                    handler.post(guard::refreshOrExit);
                }
            });
        } catch (SecurityException e) {
            Log.w(TAG, "Keyguard listener unavailable, checking lock state periodically", e);
        }
        handler.post(new Runnable() {
            @Override
            public void run() {
                guard.refreshOrExit();
                handler.postDelayed(this, 1000);
            }
        });
        Looper.loop();
    }

    private void refreshOrExit() {
        try {
            refresh();
        } catch (RemoteException e) {
            Log.e(TAG, "Status bar service unavailable", e);
            System.exit(1);
        }
    }
}
