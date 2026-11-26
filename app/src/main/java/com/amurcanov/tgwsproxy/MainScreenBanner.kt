package com.amurcanov.tgwsproxy

import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.key
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.viewinterop.AndroidView

@Composable
fun MainScreenBanner() {
    val context = LocalContext.current
    BoxWithConstraints(Modifier.fillMaxWidth().navigationBarsPadding()) {
        val width = maxWidth.value.toInt()
        if (width >= 240) {
            key(width) {
                val view = remember(context, width) {
                    YandexHomeBanner(context, width, BuildConfig.YANDEX_BANNER_UNIT_ID)
                }
                DisposableEffect(view) { onDispose { view.release() } }
                AndroidView(factory = { view }, modifier = Modifier.fillMaxWidth())
            }
        }
    }
}
