package com.amurcanov.tgwsproxy
import android.content.Context
import android.content.Intent
import android.content.ActivityNotFoundException
import android.net.Uri
import android.widget.Toast

internal fun openPlayListing(context: Context) {
    val id = "io.github.regstar2.tgwsproxy"
    for (uri in listOf("market://details?id=$id", "https://play.google.com/store/apps/details?id=$id")) {
        try {
            context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(uri)).apply {
                addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            })
            return
        } catch (_: ActivityNotFoundException) {
            // Try the browser if the Play Store is absent.
        }
    }
    Toast.makeText(context, R.string.play_unavailable, Toast.LENGTH_SHORT).show()
}
