package com.amurcanov.tgwsproxy;

import android.content.Context;
import android.view.Gravity;
import android.view.View;
import android.widget.FrameLayout;
import android.util.Log;
import com.yandex.mobile.ads.banner.BannerAdView;
import com.yandex.mobile.ads.banner.BannerAdSize;
import com.yandex.mobile.ads.banner.BannerAdEventListener;
import com.yandex.mobile.ads.common.AdRequest;
import com.yandex.mobile.ads.common.AdRequestError;
import com.yandex.mobile.ads.common.ImpressionData;
import com.yandex.mobile.ads.common.YandexAds;

/** Single adaptive slot, no retries and no proxy configuration or traffic in ad requests. */
public final class YandexHomeBanner extends FrameLayout {
    private BannerAdView banner;
    private boolean disposed;
    private static final String TAG = "TgWsProxyAds";

    public YandexHomeBanner(Context context, int widthDp, String id) {
        super(context);
        if (id == null || id.isEmpty()) return;
        YandexAds.setUserConsent(false);
        YandexAds.setLocationTracking(false);
        YandexAds.setAppAdAnalyticsReporting(false);
        YandexAds.initialize(context.getApplicationContext(), () -> {
            if (disposed) return;
            banner = new BannerAdView(context);
            BannerAdSize size = BannerAdSize.sticky(context, widthDp);
            banner.setAdSize(size);
            banner.setVisibility(View.GONE);
            addView(banner, new FrameLayout.LayoutParams(
                LayoutParams.MATCH_PARENT, size.getHeightInPixels(context), Gravity.CENTER_HORIZONTAL));
            banner.setBannerAdEventListener(new BannerAdEventListener() {
                @Override public void onAdLoaded() {
                    if (!disposed && banner != null) {
                        banner.setVisibility(View.VISIBLE);
                        Log.i(TAG, "Banner loaded");
                    }
                }
                @Override public void onAdFailedToLoad(AdRequestError error) {
                    if (!disposed && banner != null) banner.setVisibility(View.GONE);
                    Log.w(TAG, "Banner unavailable; proxy controls remain available");
                }
                @Override public void onAdClicked() {}
                @Override public void onImpression(ImpressionData data) {}
            });
            banner.loadAd(new AdRequest.Builder(id).build());
        });
    }

    public void release() {
        disposed = true;
        if (banner != null) {
            banner.setBannerAdEventListener(null);
            banner.destroy();
            removeView(banner);
            banner = null;
        }
    }
}
