from pathlib import Path

BASE = Path(".")
files = {}

files["settings.gradle.kts"] = """pluginManagement {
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
rootProject.name = "JarvisAssistant"
include(":app")
"""

files["build.gradle.kts"] = """plugins {
    id("com.android.application") version "8.5.2" apply false
    id("org.jetbrains.kotlin.android") version "1.9.24" apply false
}
"""

files["gradle.properties"] = """org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
kotlin.code.style=official
android.nonTransitiveRClass=true
"""

files["app/build.gradle.kts"] = """plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.jarvis.assistant"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.jarvis.assistant"
        minSdk = 26
        targetSdk = 34
        versionCode = 4
        versionName = "2.3"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("com.google.android.material:material:1.12.0")
}
"""

files["app/src/main/AndroidManifest.xml"] = """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools">

    <!-- Tam Yetkili Sistem ve Asistan İzinleri -->
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_MICROPHONE" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    <uses-permission android:name="android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS" />
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <uses-permission android:name="android.permission.ACCESS_WIFI_STATE" />
    <uses-permission android:name="android.permission.CHANGE_WIFI_STATE" />
    <uses-permission android:name="android.permission.WAKE_LOCK" />
    <uses-permission android:name="android.permission.VIBRATE" />
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.CALL_PHONE" />
    <uses-permission android:name="android.permission.READ_CONTACTS" />
    <uses-permission android:name="android.permission.READ_MEDIA_AUDIO" />
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" android:maxSdkVersion="32" />
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
    <uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS" />
    <uses-permission android:name="android.permission.ACCESS_NOTIFICATION_POLICY" />
    <uses-permission android:name="android.permission.BLUETOOTH_CONNECT" />
    <uses-permission
        android:name="android.permission.WRITE_SETTINGS"
        tools:ignore="ProtectedPermissions" />
    <uses-permission
        android:name="android.permission.MANAGE_EXTERNAL_STORAGE"
        tools:ignore="ScopedStorage" />
    <uses-permission
        android:name="android.permission.QUERY_ALL_PACKAGES"
        tools:ignore="QueryAllPackagesPermission" />

    <application
        android:allowBackup="true"
        android:icon="@drawable/ic_jarvis_logo"
        android:label="J.A.R.V.I.S."
        android:roundIcon="@drawable/ic_jarvis_logo"
        android:supportsRtl="true"
        android:theme="@style/Theme.Jarvis">

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:launchMode="singleTop">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <service
            android:name=".JarvisAssistantService"
            android:enabled="true"
            android:exported="false"
            android:foregroundServiceType="microphone" />

        <service
            android:name=".JarvisNotificationService"
            android:exported="true"
            android:label="J.A.R.V.I.S. Bildirim Okuyucu"
            android:permission="android.permission.BIND_NOTIFICATION_LISTENER_SERVICE">
            <intent-filter>
                <action android:name="android.service.notification.NotificationListenerService" />
            </intent-filter>
        </service>

        <service
            android:name=".JarvisAccessibilityService"
            android:exported="true"
            android:label="J.A.R.V.I.S. Tam Sistem Kontrolü"
            android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE">
            <intent-filter>
                <action android:name="android.accessibilityservice.AccessibilityService" />
            </intent-filter>
            <meta-data
                android:name="android.accessibilityservice"
                android:resource="@xml/jarvis_accessibility_config" />
        </service>
    </application>
</manifest>
"""

files["app/src/main/res/xml/jarvis_accessibility_config.xml"] = """<?xml version="1.0" encoding="utf-8"?>
<accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
    android:accessibilityEventTypes="typeWindowStateChanged"
    android:accessibilityFeedbackType="feedbackGeneric"
    android:canPerformGestures="true"
    android:notificationTimeout="100" />
"""

files["app/src/main/res/drawable/ic_jarvis_logo.xml"] = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:fillColor="#030D1A"
        android:pathData="M0,0h108v108h-108z" />
    <path
        android:fillColor="#00000000"
        android:pathData="M54,18 A36,36 0 1,1 53.99,18 Z"
        android:strokeWidth="3.5"
        android:strokeColor="#2CE6FF" />
    <path
        android:fillColor="#00000000"
        android:pathData="M54,30 A24,24 0 1,1 53.99,30 Z"
        android:strokeWidth="2.5"
        android:strokeColor="#1FB6FF" />
    <path
        android:fillColor="#2CE6FF"
        android:pathData="M54,44 A10,10 0 1,1 53.99,44 Z" />
</vector>
"""

files["app/src/main/res/drawable/bg_jarvis_screen.xml"] = """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <gradient
        android:angle="270"
        android:startColor="#020813"
        android:centerColor="#041122"
        android:endColor="#020813" />
</shape>
"""

files["app/src/main/res/drawable/bg_jarvis_card.xml"] = """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#06162A" />
    <stroke
        android:width="1.5dp"
        android:color="#0E6C9C" />
    <corners android:radius="16dp" />
</shape>
"""

files["app/src/main/res/drawable/bg_jarvis_button.xml"] = """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#0A2B4A" />
    <stroke
        android:width="1.5dp"
        android:color="#2CE6FF" />
    <corners android:radius="14dp" />
</shape>
"""

files["app/src/main/res/values/styles.xml"] = """<resources>
    <style name="Theme.Jarvis" parent="Theme.MaterialComponents.DayNight.NoActionBar">
        <item name="android:statusBarColor">#020813</item>
        <item name="android:navigationBarColor">#020813</item>
        <item name="android:windowBackground">#020813</item>
    </style>
</resources>
"""

files["app/src/main/res/layout/activity_main.xml"] = """<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/bg_jarvis_screen"
    android:fitsSystemWindows="true"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:gravity="center_horizontal"
        android:orientation="vertical"
        android:paddingHorizontal="20dp"
        android:paddingTop="32dp"
        android:paddingBottom="28dp">

        <TextView
            android:id="@+id/tvTitle"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:letterSpacing="0.28"
            android:shadowColor="#2CE6FF"
            android:shadowDx="0"
            android:shadowDy="0"
            android:shadowRadius="18"
            android:text="J.A.R.V.I.S."
            android:textColor="#3BEBFF"
            android:textSize="32sp"
            android:textStyle="bold" />

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="6dp"
            android:layout_marginBottom="20dp"
            android:letterSpacing="0.14"
            android:text="PERSONAL AI SYSTEM"
            android:textColor="#2BB9E8"
            android:textSize="13sp" />

        <!-- CARD 1: DIGITAL CLOCK -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="14dp"
            android:background="@drawable/bg_jarvis_card"
            android:gravity="center"
            android:orientation="vertical"
            android:paddingVertical="20dp"
            android:paddingHorizontal="16dp">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:letterSpacing="0.1"
                android:text="DIGITAL CLOCK"
                android:textColor="#7D94AA"
                android:textSize="12sp" />

            <TextView
                android:id="@+id/tvClockTime"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:shadowColor="#1FB6FF"
                android:shadowRadius="12"
                android:text="00:00:00"
                android:textColor="#2CE6FF"
                android:textSize="30sp" />

            <TextView
                android:id="@+id/tvClockDate"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="4dp"
                android:text="01.01.2026"
                android:textColor="#24B4E0"
                android:textSize="14sp" />
        </LinearLayout>

        <!-- CARD 2: BATTERY STATUS -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="14dp"
            android:background="@drawable/bg_jarvis_card"
            android:gravity="center"
            android:orientation="vertical"
            android:paddingVertical="20dp"
            android:paddingHorizontal="16dp">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:letterSpacing="0.1"
                android:text="BATTERY STATUS"
                android:textColor="#7D94AA"
                android:textSize="12sp" />

            <TextView
                android:id="@+id/tvBatteryPercent"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:shadowColor="#1FB6FF"
                android:shadowRadius="12"
                android:text="--%"
                android:textColor="#2CE6FF"
                android:textSize="30sp" />

            <TextView
                android:id="@+id/tvBatterySub"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="4dp"
                android:text="Sistem kontrol ediliyor"
                android:textColor="#24B4E0"
                android:textSize="14sp" />
        </LinearLayout>

        <!-- CARD 3: PHONE STORAGE -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="14dp"
            android:background="@drawable/bg_jarvis_card"
            android:gravity="center"
            android:orientation="vertical"
            android:paddingVertical="20dp"
            android:paddingHorizontal="16dp">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:letterSpacing="0.1"
                android:text="PHONE STORAGE"
                android:textColor="#7D94AA"
                android:textSize="12sp" />

            <TextView
                android:id="@+id/tvStorageTotal"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:shadowColor="#1FB6FF"
                android:shadowRadius="12"
                android:text="-- GB"
                android:textColor="#2CE6FF"
                android:textSize="30sp" />

            <TextView
                android:id="@+id/tvStorageFree"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="4dp"
                android:text="Boş alan: -- GB"
                android:textColor="#24B4E0"
                android:textSize="14sp" />
        </LinearLayout>

        <!-- CARD 4: SYSTEM -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginBottom="18dp"
            android:background="@drawable/bg_jarvis_card"
            android:gravity="center"
            android:orientation="vertical"
            android:paddingVertical="20dp"
            android:paddingHorizontal="16dp">

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:letterSpacing="0.1"
                android:text="SYSTEM"
                android:textColor="#7D94AA"
                android:textSize="12sp" />

            <TextView
                android:id="@+id/tvSystemStatus"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="8dp"
                android:shadowColor="#1FB6FF"
                android:shadowRadius="12"
                android:text="ONLINE"
                android:textColor="#2CE6FF"
                android:textSize="30sp" />

            <TextView
                android:id="@+id/tvDeviceModel"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="4dp"
                android:text="ANDROID DEVICE"
                android:textColor="#24B4E0"
                android:textSize="14sp" />
        </LinearLayout>

        <!-- CONTROLS (AppCompatButton ile Camgöbeği-Lacivert HUD Tema) -->
        <androidx.appcompat.widget.AppCompatButton
            android:id="@+id/btnToggleService"
            android:layout_width="match_parent"
            android:layout_height="52dp"
            android:layout_marginBottom="10dp"
            android:background="@drawable/bg_jarvis_button"
            android:text="JARVİS DİNLEMEYİ BAŞLAT"
            android:textColor="#3BEBFF"
            android:textSize="14sp"
            android:textStyle="bold" />

        <androidx.appcompat.widget.AppCompatButton
            android:id="@+id/btnTestOverlay"
            android:layout_width="match_parent"
            android:layout_height="48dp"
            android:layout_marginBottom="10dp"
            android:background="@drawable/bg_jarvis_card"
            android:text="HAREKETLİ GÖRSELİ TEST ET"
            android:textColor="#24B4E0"
            android:textSize="13sp" />

        <androidx.appcompat.widget.AppCompatButton
            android:id="@+id/btnPermissions"
            android:layout_width="match_parent"
            android:layout_height="48dp"
            android:background="@drawable/bg_jarvis_card"
            android:text="TAM YETKİ İZİNLERİNİ AÇ"
            android:textColor="#7D94AA"
            android:textSize="13sp" />

    </LinearLayout>
</ScrollView>
"""

files["app/src/main/java/com/jarvis/assistant/JarvisAccessibilityService.kt"] = """package com.jarvis.assistant

import android.accessibilityservice.AccessibilityService
import android.os.Build
import android.view.accessibility.AccessibilityEvent

class JarvisAccessibilityService : AccessibilityService() {

    companion object {
        var instance: JarvisAccessibilityService? = null
    }

    override fun onServiceConnected() {
        super.onServiceConnected()
        instance = this
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent?) {}

    override fun onInterrupt() {}

    override fun onDestroy() {
        instance = null
        super.onDestroy()
    }

    fun lockScreen(): Boolean {
        return if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
            performGlobalAction(GLOBAL_ACTION_LOCK_SCREEN)
        } else false
    }

    fun takeScreenshot(): Boolean {
        return if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
            performGlobalAction(GLOBAL_ACTION_TAKE_SCREENSHOT)
        } else false
    }

    fun goHome(): Boolean = performGlobalAction(GLOBAL_ACTION_HOME)
    fun goBack(): Boolean = performGlobalAction(GLOBAL_ACTION_BACK)
    fun openNotifications(): Boolean = performGlobalAction(GLOBAL_ACTION_NOTIFICATIONS)
}
"""

files["app/src/main/java/com/jarvis/assistant/JarvisCoreView.kt"] = """package com.jarvis.assistant

import android.animation.ValueAnimator
import android.content.Context
import android.graphics.*
import android.view.View
import android.view.animation.LinearInterpolator
import kotlin.math.abs
import kotlin.math.cos
import kotlin.math.min
import kotlin.math.sin

class JarvisCoreView(context: Context) : View(context) {

    var statusText: String = "SİZİ DİNLİYORUM EFENDİM..."
        set(value) {
            field = value
            invalidate()
        }

    private var rotationAngle = 0f
    private var pulsePhase = 0f

    private val bgPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = Color.parseColor("#E0020B17")
    }

    private val ringPaintOuter = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 8f
        color = Color.parseColor("#2CE6FF")
        maskFilter = BlurMaskFilter(12f, BlurMaskFilter.Blur.NORMAL)
    }

    private val ringPaintMid = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 5f
        color = Color.parseColor("#1FB6FF")
    }

    private val ringPaintInner = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.STROKE
        strokeWidth = 3f
        color = Color.parseColor("#88F4FF")
    }

    private val coreGlowPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
        color = Color.parseColor("#442CE6FF")
        maskFilter = BlurMaskFilter(32f, BlurMaskFilter.Blur.NORMAL)
    }

    private val coreCenterPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        style = Paint.Style.FILL
        color = Color.parseColor("#2CE6FF")
    }

    private val titlePaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = Color.parseColor("#3BEBFF")
        textSize = 54f
        textAlign = Paint.Align.CENTER
        typeface = Typeface.create(Typeface.MONOSPACE, Typeface.BOLD)
        letterSpacing = 0.25f
    }

    private val statusPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = Color.parseColor("#B5F5FF")
        textSize = 34f
        textAlign = Paint.Align.CENTER
        typeface = Typeface.create(Typeface.SANS_SERIF, Typeface.NORMAL)
    }

    private val animator = ValueAnimator.ofFloat(0f, 360f).apply {
        duration = 3200L
        repeatCount = ValueAnimator.INFINITE
        interpolator = LinearInterpolator()
        addUpdateListener {
            rotationAngle = it.animatedValue as Float
            pulsePhase = (rotationAngle * Math.PI / 180.0).toFloat()
            invalidate()
        }
    }

    override fun onAttachedToWindow() {
        super.onAttachedToWindow()
        setLayerType(LAYER_TYPE_SOFTWARE, null)
        animator.start()
    }

    override fun onDetachedFromWindow() {
        animator.cancel()
        super.onDetachedFromWindow()
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        val w = width.toFloat()
        val h = height.toFloat()
        val cx = w / 2f
        val cy = h / 2f - 40f
        val baseRadius = min(w, h) * 0.28f

        canvas.drawRect(0f, 0f, w, h, bgPaint)

        val pulse = 1f + 0.08f * sin(pulsePhase * 3f)

        canvas.drawCircle(cx, cy, baseRadius * 0.65f * pulse, coreGlowPaint)

        val outerRect = RectF(cx - baseRadius, cy - baseRadius, cx + baseRadius, cy + baseRadius)
        for (i in 0 until 4) {
            val start = rotationAngle + i * 90f
            canvas.drawArc(outerRect, start, 55f, false, ringPaintOuter)
        }

        val midR = baseRadius * 0.74f
        val midRect = RectF(cx - midR, cy - midR, cx + midR, cy + midR)
        for (i in 0 until 6) {
            val start = -rotationAngle * 1.5f + i * 60f
            canvas.drawArc(midRect, start, 35f, false, ringPaintMid)
        }

        val innerR = baseRadius * 0.48f * pulse
        canvas.drawCircle(cx, cy, innerR, ringPaintInner)
        canvas.drawCircle(cx, cy, baseRadius * 0.22f * pulse, coreCenterPaint)

        val tickCount = 24
        for (i in 0 until tickCount) {
            val angle = Math.toRadians((i * (360.0 / tickCount)) + rotationAngle * 0.5)
            val wave = 12f + 16f * abs(sin(pulsePhase * 4f + i))
            val r1 = baseRadius * 1.08f
            val r2 = r1 + wave
            canvas.drawLine(
                cx + (r1 * cos(angle)).toFloat(),
                cy + (r1 * sin(angle)).toFloat(),
                cx + (r2 * cos(angle)).toFloat(),
                cy + (r2 * sin(angle)).toFloat(),
                ringPaintMid
            )
        }

        canvas.drawText("J.A.R.V.I.S.", cx, cy + baseRadius + 110f, titlePaint)
        canvas.drawText(statusText, cx, cy + baseRadius + 175f, statusPaint)
    }
}
"""

files["app/src/main/java/com/jarvis/assistant/JarvisOverlayManager.kt"] = """package com.jarvis.assistant

import android.content.Context
import android.graphics.PixelFormat
import android.os.Build
import android.os.Handler
import android.os.Looper
import android.provider.Settings
import android.view.Gravity
import android.view.WindowManager

class JarvisOverlayManager(private val context: Context) {

    private val windowManager = context.getSystemService(Context.WINDOW_SERVICE) as WindowManager
    private val handler = Handler(Looper.getMainLooper())
    private var coreView: JarvisCoreView? = null

    fun show(status: String = "SİZİ DİNLİYORUM EFENDİM...") {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M && !Settings.canDrawOverlays(context)) {
            return
        }
        handler.post {
            handler.removeCallbacksAndMessages(null)
            if (coreView != null) {
                coreView?.statusText = status
                return@post
            }
            val view = JarvisCoreView(context).apply {
                statusText = status
                setOnClickListener { hide() }
            }
            val type = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
            } else {
                @Suppress("DEPRECATION")
                WindowManager.LayoutParams.TYPE_PHONE
            }
            val params = WindowManager.LayoutParams(
                WindowManager.LayoutParams.MATCH_PARENT,
                WindowManager.LayoutParams.MATCH_PARENT,
                type,
                WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE or
                    WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN or
                    WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON,
                PixelFormat.TRANSLUCENT
            ).apply {
                gravity = Gravity.CENTER
            }
            try {
                windowManager.addView(view, params)
                coreView = view
            } catch (_: Exception) {
            }
        }
    }

    fun updateStatus(status: String) {
        handler.post {
            coreView?.statusText = status
        }
    }

    fun hide(delayMs: Long = 0L) {
        handler.postDelayed({
            coreView?.let {
                try {
                    windowManager.removeView(it)
                } catch (_: Exception) {
                }
                coreView = null
            }
        }, delayMs)
    }
}
"""

files["app/src/main/java/com/jarvis/assistant/JarvisAssistantService.kt"] = """package com.jarvis.assistant

import android.app.*
import android.content.Context
import android.content.Intent
import android.content.pm.ServiceInfo
import android.hardware.camera2.CameraManager
import android.media.AudioManager
import android.media.MediaPlayer
import android.view.KeyEvent
import android.provider.MediaStore
import android.content.ContentUris
import android.os.*
import android.provider.Settings
import android.speech.RecognitionListener
import android.speech.RecognizerIntent
import android.speech.SpeechRecognizer
import android.speech.tts.TextToSpeech
import android.speech.tts.UtteranceProgressListener
import androidx.core.app.NotificationCompat
import java.text.SimpleDateFormat
import java.util.*

class JarvisAssistantService : Service(), TextToSpeech.OnInitListener {

    companion object {
        const val CHANNEL_ID = "jarvis_assistant_channel"
        const val ACTION_TEST_OVERLAY = "com.jarvis.assistant.TEST_OVERLAY"
        const val ACTION_SPEAK_WHATSAPP = "com.jarvis.assistant.SPEAK_WHATSAPP"
        const val EXTRA_TEXT = "extra_text"
        var isRunning = false
    }

    private lateinit var overlayManager: JarvisOverlayManager
    private var tts: TextToSpeech? = null
    private var speechRecognizer: SpeechRecognizer? = null
    private var cpuWakeLock: PowerManager.WakeLock? = null
    private val handler = Handler(Looper.getMainLooper())
    // Yalnızca dinlemeyi yeniden başlatma görevini iptal eder; tanıyıcı kurulumunu silmez.
    private val restartRunnable = object : Runnable {
        override fun run() {
            if (isRunning && !isSpeaking) listenOnce()
        }
    }
    private var awaitingCommand = false
    private var isSpeaking = false
    private var ttsReady = false

    override fun onCreate() {
        super.onCreate()
        isRunning = true
        // Ekran kapalıyken CPU'nun ses tanımayı askıya almaması için kısmi kilit.
        // Foreground microphone service ile birlikte kullanılır.
        try {
            val pm = getSystemService(Context.POWER_SERVICE) as PowerManager
            cpuWakeLock = pm.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "Jarvis:VoiceMonitor").apply {
                setReferenceCounted(false)
                acquire()
            }
        } catch (_: Exception) { }
        overlayManager = JarvisOverlayManager(this)
        tts = TextToSpeech(this, this)
        createNotificationChannel()
        val notification = NotificationCompat.Builder(this, CHANNEL_ID)
            .setContentTitle("J.A.R.V.I.S. Aktif")
            .setContentText("'Jarvis' komutu ve WhatsApp bildirimleri dinleniyor")
            .setSmallIcon(R.drawable.ic_jarvis_logo)
            .setOngoing(true)
            .build()

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            startForeground(1001, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_MICROPHONE)
        } else {
            startForeground(1001, notification)
        }
        initRecognizer()
        scheduleRestart(150L)
    }

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        when (intent?.action) {
            ACTION_TEST_OVERLAY -> {
                vibratePulse()
                overlayManager.show("J.A.R.V.I.S. SİSTEMİ HAZIR EFENDİM")
                speak("Sistemler aktif, sizi dinliyorum efendim.", resumeListeningAfter = false)
                overlayManager.hide(3200L)
            }
            ACTION_SPEAK_WHATSAPP -> {
                val msg = intent.getStringExtra(EXTRA_TEXT) ?: return START_STICKY
                speak(msg, resumeListeningAfter = isRunning)
            }
        }
        return START_STICKY
    }

    override fun onInit(status: Int) {
        if (status == TextToSpeech.SUCCESS) {
            tts?.language = Locale("tr", "TR")
            tts?.setOnUtteranceProgressListener(object : UtteranceProgressListener() {
                override fun onStart(utteranceId: String?) {
                    isSpeaking = true
                }

                override fun onDone(utteranceId: String?) {
                    isSpeaking = false
                    if (utteranceId == "RESUME_LISTEN" && isRunning) {
                        handler.post { listenOnce() }
                    }
                }

                @Deprecated("Deprecated in Java")
                override fun onError(utteranceId: String?) {
                    isSpeaking = false
                    if (utteranceId == "RESUME_LISTEN" && isRunning) {
                        handler.post { listenOnce() }
                    }
                }
            })
            ttsReady = true
        }
    }

    private fun speak(text: String, resumeListeningAfter: Boolean = true) {
        if (!ttsReady) {
            if (resumeListeningAfter && isRunning) scheduleRestart(300L)
            return
        }
        isSpeaking = true
        handler.post {
            try {
                speechRecognizer?.cancel()
            } catch (_: Exception) {
            }
        }
        val uid = if (resumeListeningAfter) "RESUME_LISTEN" else "NO_RESUME"
        tts?.speak(text, TextToSpeech.QUEUE_FLUSH, null, uid)
    }

    private fun vibratePulse() {
        try {
            val v = getSystemService(Context.VIBRATOR_SERVICE) as Vibrator
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                v.vibrate(VibrationEffect.createOneShot(45L, VibrationEffect.DEFAULT_AMPLITUDE))
            } else {
                @Suppress("DEPRECATION")
                v.vibrate(45L)
            }
        } catch (_: Exception) {
        }
    }

    private fun initRecognizer() {
        handler.post {
            if (!SpeechRecognizer.isRecognitionAvailable(this)) return@post
            speechRecognizer?.destroy()
            speechRecognizer = SpeechRecognizer.createSpeechRecognizer(this).apply {
                setRecognitionListener(object : RecognitionListener {
                    override fun onReadyForSpeech(params: Bundle?) {}
                    override fun onBeginningOfSpeech() {}
                    override fun onRmsChanged(rmsdB: Float) {
                        // Müzik çalarken de mikrofon açık kalır; JARVIS uyandırma
                        // kelimesini ekran kilitliyken de algılamayı sürdürür.
                    }
                    override fun onBufferReceived(buffer: ByteArray?) {}
                    override fun onEndOfSpeech() {}

                    override fun onError(error: Int) {
                        if (isSpeaking) return
                        if (awaitingCommand) {
                            awaitingCommand = false
                            overlayManager.hide(400L)
                        }
                        scheduleRestart(150L)
                    }

                    override fun onResults(results: Bundle?) {
                        if (isSpeaking) return
                        val matches = results?.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)
                        val spoken = matches?.firstOrNull()?.lowercase(Locale("tr", "TR")) ?: ""
                        handleSpeechResult(spoken)
                    }

                    override fun onPartialResults(partialResults: Bundle?) {
                        if (isSpeaking) return
                        val matches = partialResults?.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)
                        val spoken = matches?.firstOrNull()?.lowercase(Locale("tr", "TR")) ?: ""

                        // Komut beklenirken kısmi sonucu ekranda göster; komutu
                        // erken çalıştırma, kesin sonuç onResults içinde işlenir.
                        if (awaitingCommand) {
                            if (spoken.isNotBlank()) {
                                overlayManager.updateStatus(spoken.uppercase(Locale("tr", "TR")))
                            }
                            return
                        }

                        if (containsWakeWord(spoken)) {
                            val remainder = stripWakeWord(spoken)
                            if (remainder.isEmpty()) {
                                awaitingCommand = true
                                vibratePulse()
                                overlayManager.show("SİZİ DİNLİYORUM EFENDİM...")
                                try {
                                    speechRecognizer?.cancel()
                                } catch (_: Exception) {
                                }
                                speak("Buyurun efendim.", resumeListeningAfter = true)
                            }
                        }
                    }

                    override fun onEvent(eventType: Int, params: Bundle?) {}
                })
            }
        }
    }

    private fun isMusicPlaying(): Boolean {
        return try {
            val audioManager = getSystemService(Context.AUDIO_SERVICE) as AudioManager
            audioManager.isMusicActive
        } catch (_: Exception) {
            false
        }
    }

    private fun listenOnce() {
        if (!isRunning || isSpeaking) return
        val intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).apply {
            putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
            putExtra(RecognizerIntent.EXTRA_LANGUAGE, "tr-TR")
            putExtra(RecognizerIntent.EXTRA_PARTIAL_RESULTS, true)
            putExtra(RecognizerIntent.EXTRA_MAX_RESULTS, 1)
            // Konuşma bittikten sonra daha kısa bekle; bazı tanıma servisleri
            // bu süreleri dikkate almayabilir.
            putExtra(RecognizerIntent.EXTRA_SPEECH_INPUT_COMPLETE_SILENCE_LENGTH_MILLIS, 350L)
            putExtra(RecognizerIntent.EXTRA_SPEECH_INPUT_POSSIBLY_COMPLETE_SILENCE_LENGTH_MILLIS, 250L)
        }
        try {
            speechRecognizer?.startListening(intent)
        } catch (_: Exception) {
            scheduleRestart(400L)
        }
    }

    private fun scheduleRestart(delayMs: Long) {
        // removeCallbacksAndMessages(null) kullanılmamalı:
        // initRecognizer() tarafından sıraya alınan tanıyıcı kurulumunu da iptal eder.
        handler.removeCallbacks(restartRunnable)
        handler.postDelayed(restartRunnable, delayMs)
    }

    private fun containsWakeWord(text: String): Boolean {
        return text.contains("jarvis") ||
            text.contains("carvis") ||
            text.contains("yarvis") ||
            text.contains("jarviz")
    }

    private fun stripWakeWord(text: String): String {
        return text
            .replace("hey jarvis", "")
            .replace("jarvis", "")
            .replace("carvis", "")
            .replace("yarvis", "")
            .replace("jarviz", "")
            .trim()
    }

    private fun isSelfEcho(text: String): Boolean {
        val clean = text.trim()
        return clean == "efendim" ||
            clean == "buyurun" ||
            clean == "buyurun efendim" ||
            clean.contains("komut alındı") ||
            clean.contains("sizi dinliyorum")
    }

    private fun handleSpeechResult(spoken: String) {
        if (spoken.isBlank() || isSelfEcho(spoken)) {
            if (awaitingCommand) {
                awaitingCommand = false
                overlayManager.hide(300L)
            }
            scheduleRestart(120L)
            return
        }

        if (!awaitingCommand) {
            if (containsWakeWord(spoken)) {
                val remainder = stripWakeWord(spoken)
                if (remainder.length > 2) {
                    vibratePulse()
                    overlayManager.show(remainder.uppercase(Locale("tr", "TR")))
                    executeCommand(remainder)
                } else {
                    awaitingCommand = true
                    vibratePulse()
                    overlayManager.show("SİZİ DİNLİYORUM EFENDİM...")
                    speak("Buyurun efendim.", resumeListeningAfter = true)
                }
            } else {
                scheduleRestart(100L)
            }
        } else {
            awaitingCommand = false
            overlayManager.updateStatus(spoken.uppercase(Locale("tr", "TR")))
            executeCommand(spoken)
        }
    }

    override fun onDestroy() {
        isRunning = false
        handler.removeCallbacksAndMessages(null)
        try { speechRecognizer?.cancel() } catch (_: Exception) { }
        try { speechRecognizer?.destroy() } catch (_: Exception) { }
        speechRecognizer = null
        try { cpuWakeLock?.let { if (it.isHeld) it.release() } } catch (_: Exception) { }
        cpuWakeLock = null
        try { tts?.shutdown() } catch (_: Exception) { }
        super.onDestroy()
    }

    private fun executeCommand(cmd: String) {
        val audio = getSystemService(Context.AUDIO_SERVICE) as AudioManager
        when {
            cmd.contains("saat") -> {
                val time = SimpleDateFormat("HH:mm", Locale("tr", "TR")).format(Date())
                val reply = "Saat $time efendim."
                overlayManager.updateStatus(reply.uppercase(Locale("tr", "TR")))
                speak(reply)
            }
            cmd.contains("pil") || cmd.contains("şarj") -> {
                val bm = getSystemService(Context.BATTERY_SERVICE) as BatteryManager
                val pct = bm.getIntProperty(BatteryManager.BATTERY_PROPERTY_CAPACITY)
                val reply = "Pil seviyesi yüzde $pct efendim."
                overlayManager.updateStatus(reply.uppercase(Locale("tr", "TR")))
                speak(reply)
            }
            cmd.contains("depolama") || cmd.contains("hafıza") -> {
                val stat = StatFs(Environment.getDataDirectory().path)
                val freeGb = stat.availableBytes / (1024.0 * 1024.0 * 1024.0)
                val reply = String.format(Locale("tr", "TR"), "%.1f gigabayt boş alan var efendim.", freeGb)
                overlayManager.updateStatus(reply.uppercase(Locale("tr", "TR")))
                speak(reply)
            }
            // MÜZİK KOMUTLARI: Samsung Music ve telefondaki yerel ses dosyaları
            (cmd.contains("samsung music") || cmd.contains("samsung müzik") ||
                cmd.contains("müzik uygulaması") || cmd.contains("müzik çalar") ||
                cmd == "müzik aç" || cmd == "müziği aç") -> {
                openSamsungMusic()
            }
            (cmd.contains("sonraki şarkı") || cmd.contains("sonraki müzik") ||
                cmd.contains("diğer şarkı") || cmd.contains("şarkıyı geç")) -> {
                sendMediaKey(KeyEvent.KEYCODE_MEDIA_NEXT)
                speak("Sonraki şarkıya geçiyorum efendim.")
            }
            (cmd.contains("önceki şarkı") || cmd.contains("önceki müzik")) -> {
                sendMediaKey(KeyEvent.KEYCODE_MEDIA_PREVIOUS)
                speak("Önceki şarkıya dönüyorum efendim.")
            }
            (cmd.contains("müziği durdur") || cmd.contains("müzik durdur") ||
                cmd.contains("şarkıyı durdur") || cmd.contains("müziği kapat")) -> {
                sendMediaKey(KeyEvent.KEYCODE_MEDIA_PAUSE)
                speak("Müziği durdurdum efendim.")
            }
            (cmd.contains("müziği devam") || cmd.contains("müziği sürdür") ||
                cmd.contains("müziği oynat") || cmd.contains("müzik çal") ||
                cmd.contains("şarkı çal")) -> {
                playLocalMusicOrOpenApp()
            }
            (cmd.contains("müzik dosyalar") || cmd.contains("müziklerimi göster") ||
                cmd.contains("müzik klasörü")) -> {
                openSamsungMusic()
            }
            cmd.contains("whatsapp") -> {
                speak("WhatsApp açılıyor efendim.")
                launchPackage("com.whatsapp")
            }
            cmd.contains("youtube") -> {
                speak("YouTube açılıyor efendim.")
                launchPackage("com.google.android.youtube")
            }
            cmd.contains("ayarlar") -> {
                speak("Ayarlar açılıyor efendim.")
                startActivity(Intent(Settings.ACTION_SETTINGS).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))
            }
            cmd.contains("wifi") || cmd.contains("internet") -> {
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                    startActivity(Intent(Settings.Panel.ACTION_WIFI).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))
                } else {
                    startActivity(Intent(Settings.ACTION_WIFI_SETTINGS).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))
                }
                speak("Wi-Fi paneli açıldı efendim.")
            }
            cmd.contains("ses") && (cmd.contains("aç") || cmd.contains("yükselt") || cmd.contains("artır")) -> {
                audio.adjustStreamVolume(AudioManager.STREAM_MUSIC, AudioManager.ADJUST_RAISE, AudioManager.FLAG_SHOW_UI)
                speak("Ses yükseltildi efendim.")
            }
            cmd.contains("ses") && (cmd.contains("kıs") || cmd.contains("azalt")) -> {
                audio.adjustStreamVolume(AudioManager.STREAM_MUSIC, AudioManager.ADJUST_LOWER, AudioManager.FLAG_SHOW_UI)
                speak("Ses kısıldı efendim.")
            }
            cmd.contains("fener") && (cmd.contains("aç") || cmd.contains("yak")) -> {
                setTorch(true)
                speak("El feneri açıldı efendim.")
            }
            cmd.contains("fener") && cmd.contains("kapat") -> {
                setTorch(false)
                speak("El feneri kapatıldı efendim.")
            }
            cmd.contains("ekran") && cmd.contains("kilitle") -> {
                val ok = JarvisAccessibilityService.instance?.lockScreen() == true
                if (!ok) speak("Ekran kilitleme için erişilebilirlik izni gerekli efendim.")
            }
            cmd.contains("ekran görüntüsü") -> {
                val ok = JarvisAccessibilityService.instance?.takeScreenshot() == true
                if (ok) speak("Ekran görüntüsü alındı efendim.") else speak("Erişilebilirlik izni gerekli efendim.")
            }
            cmd.contains("ana ekran") -> {
                JarvisAccessibilityService.instance?.goHome()
                speak("Ana ekrana dönüldü efendim.")
            }
            cmd.contains("bildirim") -> {
                JarvisAccessibilityService.instance?.openNotifications()
            }
            cmd.contains("kapat") || cmd.contains("gizle") -> {
                speak("Görüşmek üzere efendim.")
            }
            else -> {
                speak("Komut alındı: $cmd")
            }
        }
        overlayManager.hide(2200L)
    }

    private fun openSamsungMusic() {
        val packages = listOf("com.sec.android.app.music", "com.samsung.android.app.music")
        val launch = packages.firstNotNullOfOrNull { packageName ->
            packageManager.getLaunchIntentForPackage(packageName)
        }
        if (launch != null) {
            launch.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            startActivity(launch)
            speak("Samsung Music açılıyor efendim.")
        } else {
            speak("Samsung Music bulunamadı. Uygulamanın telefonda yüklü olduğundan emin olun efendim.")
        }
    }

    private fun playLocalMusicOrOpenApp() {
        val permission = if (Build.VERSION.SDK_INT >= 33) {
            android.Manifest.permission.READ_MEDIA_AUDIO
        } else {
            android.Manifest.permission.READ_EXTERNAL_STORAGE
        }
        if (checkSelfPermission(permission) != android.content.pm.PackageManager.PERMISSION_GRANTED) {
            speak("Müzik dosyalarına erişebilmem için ses dosyaları iznini vermeniz gerekiyor efendim.")
            return
        }
        try {
            val collection = MediaStore.Audio.Media.EXTERNAL_CONTENT_URI
            val projection = arrayOf(MediaStore.Audio.Media._ID, MediaStore.Audio.Media.TITLE)
            val selection = "${MediaStore.Audio.Media.IS_MUSIC} != 0"
            val sort = "${MediaStore.Audio.Media.DATE_ADDED} DESC"
            contentResolver.query(collection, projection, selection, null, sort)?.use { cursor ->
                if (cursor.moveToFirst()) {
                    val idIndex = cursor.getColumnIndexOrThrow(MediaStore.Audio.Media._ID)
                    val titleIndex = cursor.getColumnIndexOrThrow(MediaStore.Audio.Media.TITLE)
                    val id = cursor.getLong(idIndex)
                    val title = cursor.getString(titleIndex) ?: "Müzik dosyası"
                    val uri = ContentUris.withAppendedId(collection, id)
                    val viewIntent = Intent(Intent.ACTION_VIEW).apply {
                        setDataAndType(uri, "audio/*")
                        addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_GRANT_READ_URI_PERMISSION)
                    }
                    if (viewIntent.resolveActivity(packageManager) != null) {
                        speak("$title çalınmak üzere açılıyor efendim.")
                        startActivity(viewIntent)
                        return
                    }
                }
            }
        } catch (_: SecurityException) {
            speak("Müzik dosyalarına erişim izni verilmemiş efendim.")
            return
        } catch (_: Exception) {
            // Medya sağlayıcısı yanıt vermezse müzik uygulamasını açmayı dene.
        }
        openSamsungMusic()
    }

    private fun sendMediaKey(keyCode: Int) {
        try {
            val audio = getSystemService(Context.AUDIO_SERVICE) as AudioManager
            audio.dispatchMediaKeyEvent(KeyEvent(KeyEvent.ACTION_DOWN, keyCode))
            audio.dispatchMediaKeyEvent(KeyEvent(KeyEvent.ACTION_UP, keyCode))
        } catch (_: Exception) {
            openSamsungMusic()
        }
    }

    private fun launchPackage(pkg: String) {
        packageManager.getLaunchIntentForPackage(pkg)?.let {
            it.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            startActivity(it)
        }
    }

    private fun setTorch(enabled: Boolean) {
        try {
            val cam = getSystemService(Context.CAMERA_SERVICE) as CameraManager
            val id = cam.cameraIdList.firstOrNull() ?: return
            cam.setTorchMode(id, enabled)
        } catch (_: Exception) {
        }
    }

    private fun createNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(
                CHANNEL_ID,
                "J.A.R.V.I.S. Arka Plan Servisi",
                NotificationManager.IMPORTANCE_LOW
            )
            val nm = getSystemService(NotificationManager::class.java)
            nm.createNotificationChannel(channel)
        }
    }

    override fun onDestroy() {
        isRunning = false
        handler.removeCallbacksAndMessages(null)
        speechRecognizer?.destroy()
        tts?.shutdown()
        overlayManager.hide()
        super.onDestroy()
    }

    override fun onBind(intent: Intent?): IBinder? = null
}
"""

files["app/src/main/java/com/jarvis/assistant/JarvisNotificationService.kt"] = """package com.jarvis.assistant

import android.app.Notification
import android.content.Intent
import android.os.Build
import android.service.notification.NotificationListenerService
import android.service.notification.StatusBarNotification

class JarvisNotificationService : NotificationListenerService() {

    private var lastSpokenKey = ""

    override fun onNotificationPosted(sbn: StatusBarNotification?) {
        if (sbn == null) return
        if (sbn.packageName != "com.whatsapp") return

        val extras = sbn.notification.extras
        val title = extras.getCharSequence(Notification.EXTRA_TITLE)?.toString()?.trim() ?: return
        val text = extras.getCharSequence(Notification.EXTRA_TEXT)?.toString()?.trim() ?: return

        if (title == "WhatsApp" || text.contains("yeni mesaj")) return

        val key = "${sbn.postTime}_${title}_${text}"
        if (key == lastSpokenKey) return
        lastSpokenKey = key

        val intent = Intent(this, JarvisAssistantService::class.java).apply {
            action = JarvisAssistantService.ACTION_SPEAK_WHATSAPP
            putExtra(JarvisAssistantService.EXTRA_TEXT, "Efendim, $title kişisinden yeni bir mesaj var: $text")
        }
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            startForegroundService(intent)
        } else {
            startService(intent)
        }
    }
}
"""

files["app/src/main/java/com/jarvis/assistant/MainActivity.kt"] = """package com.jarvis.assistant

import android.Manifest
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.net.ConnectivityManager
import android.net.NetworkCapabilities
import android.net.Uri
import android.os.*
import android.provider.Settings
import android.widget.Button
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import java.text.SimpleDateFormat
import java.util.*

class MainActivity : AppCompatActivity() {

    private lateinit var tvClockTime: TextView
    private lateinit var tvClockDate: TextView
    private lateinit var tvBatteryPercent: TextView
    private lateinit var tvBatterySub: TextView
    private lateinit var tvStorageTotal: TextView
    private lateinit var tvStorageFree: TextView
    private lateinit var tvDeviceModel: TextView
    private lateinit var btnToggleService: Button

    private val handler = Handler(Looper.getMainLooper())
    private val updateRunnable = object : Runnable {
        override fun run() {
            updateDashboard()
            handler.postDelayed(this, 1000L)
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        tvClockTime = findViewById(R.id.tvClockTime)
        tvClockDate = findViewById(R.id.tvClockDate)
        tvBatteryPercent = findViewById(R.id.tvBatteryPercent)
        tvBatterySub = findViewById(R.id.tvBatterySub)
        tvStorageTotal = findViewById(R.id.tvStorageTotal)
        tvStorageFree = findViewById(R.id.tvStorageFree)
        tvDeviceModel = findViewById(R.id.tvDeviceModel)
        btnToggleService = findViewById(R.id.btnToggleService)

        val btnTestOverlay: Button = findViewById(R.id.btnTestOverlay)
        val btnPermissions: Button = findViewById(R.id.btnPermissions)

        tvDeviceModel.text = "${Build.MANUFACTURER.uppercase()} ${Build.MODEL.uppercase()}"

        btnToggleService.setOnClickListener {
            if (JarvisAssistantService.isRunning) {
                stopService(Intent(this, JarvisAssistantService::class.java))
                btnToggleService.text = "JARVİS DİNLEMEYİ BAŞLAT"
            } else {
                startJarvisService()
            }
        }

        btnTestOverlay.setOnClickListener {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M && !Settings.canDrawOverlays(this)) {
                openOverlayPermission()
            } else {
                val intent = Intent(this, JarvisAssistantService::class.java).apply {
                    action = JarvisAssistantService.ACTION_TEST_OVERLAY
                }
                ContextCompat.startForegroundService(this, intent)
            }
        }

        btnPermissions.setOnClickListener {
            requestAllPrivilegedPermissions()
        }

        requestRuntimePermissions()
    }

    override fun onResume() {
        super.onResume()
        btnToggleService.text = if (JarvisAssistantService.isRunning) {
            "JARVİS DİNLEMEYİ DURDUR"
        } else {
            "JARVİS DİNLEMEYİ BAŞLAT"
        }
        handler.post(updateRunnable)
    }

    override fun onPause() {
        handler.removeCallbacks(updateRunnable)
        super.onPause()
    }

    private fun startJarvisService() {
        if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED) {
            requestRuntimePermissions()
            return
        }
        val intent = Intent(this, JarvisAssistantService::class.java)
        ContextCompat.startForegroundService(this, intent)
        btnToggleService.text = "JARVİS DİNLEMEYİ DURDUR"
    }

    private fun updateDashboard() {
        val now = Date()
        tvClockTime.text = SimpleDateFormat("HH:mm:ss", Locale.getDefault()).format(now)
        tvClockDate.text = SimpleDateFormat("dd.MM.yyyy", Locale.getDefault()).format(now)

        val bm = getSystemService(Context.BATTERY_SERVICE) as BatteryManager
        val pct = bm.getIntProperty(BatteryManager.BATTERY_PROPERTY_CAPACITY)
        tvBatteryPercent.text = "$pct%"
        tvBatterySub.text = if (hasInternet()) "Veri bağlantısı aktif" else "Veri bağlantısı bekleniyor"

        val stat = StatFs(Environment.getDataDirectory().path)
        val totalGb = stat.totalBytes / (1024.0 * 1024.0 * 1024.0)
        val freeGb = stat.availableBytes / (1024.0 * 1024.0 * 1024.0)
        tvStorageTotal.text = String.format(Locale.US, "%.2f GB", totalGb)
        tvStorageFree.text = String.format(Locale.US, "Boş alan: %.2f GB", freeGb)
    }

    private fun hasInternet(): Boolean {
        val cm = getSystemService(Context.CONNECTIVITY_SERVICE) as ConnectivityManager
        val net = cm.activeNetwork ?: return false
        val caps = cm.getNetworkCapabilities(net) ?: return false
        return caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET)
    }

    private fun requestRuntimePermissions() {
        val perms = mutableListOf(
            Manifest.permission.RECORD_AUDIO,
            Manifest.permission.CAMERA,
            Manifest.permission.CALL_PHONE,
            Manifest.permission.READ_CONTACTS,
            Manifest.permission.ACCESS_FINE_LOCATION
        )
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
            perms.add(Manifest.permission.POST_NOTIFICATIONS)
            perms.add(Manifest.permission.READ_MEDIA_AUDIO)
        } else {
            perms.add(Manifest.permission.READ_EXTERNAL_STORAGE)
        }
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            perms.add(Manifest.permission.BLUETOOTH_CONNECT)
        }
        ActivityCompat.requestPermissions(this, perms.toTypedArray(), 101)
    }

    private fun openOverlayPermission() {
        Toast.makeText(this, "Lütfen 'Diğer uygulamaların üzerinde göster' iznini açın", Toast.LENGTH_LONG).show()
        startActivity(Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION, Uri.parse("package:$packageName")))
    }

    private fun requestAllPrivilegedPermissions() {
        requestRuntimePermissions()
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M && !Settings.canDrawOverlays(this)) {
            openOverlayPermission()
            return
        }
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M && !Settings.System.canWrite(this)) {
            Toast.makeText(this, "Lütfen 'Sistem ayarlarını değiştir' iznini açın", Toast.LENGTH_LONG).show()
            startActivity(Intent(Settings.ACTION_MANAGE_WRITE_SETTINGS, Uri.parse("package:$packageName")))
            return
        }
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R && !Environment.isExternalStorageManager()) {
            Toast.makeText(this, "Lütfen 'Tüm dosyalara erişim' iznini açın", Toast.LENGTH_LONG).show()
            startActivity(Intent(Settings.ACTION_MANAGE_APP_ALL_FILES_ACCESS_PERMISSION, Uri.parse("package:$packageName")))
            return
        }
        try {
            val pm = getSystemService(Context.POWER_SERVICE) as PowerManager
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M && !pm.isIgnoringBatteryOptimizations(packageName)) {
                startActivity(Intent(Settings.ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, Uri.parse("package:$packageName")))
                return
            }
        } catch (_: Exception) {
        }
        if (JarvisAccessibilityService.instance == null) {
            Toast.makeText(this, "Yüklü uygulamalar > J.A.R.V.I.S. erişilebilirlik iznini açın", Toast.LENGTH_LONG).show()
            startActivity(Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS))
            return
        }
        Toast.makeText(this, "Bildirim erişiminden J.A.R.V.I.S.'i kontrol edin", Toast.LENGTH_LONG).show()
        startActivity(Intent(Settings.ACTION_NOTIFICATION_LISTENER_SETTINGS))
    }
}
"""

files["README.md"] = "J.A.R.V.I.S. Android Project v2.3 - Foreground microphone service; screen-off CPU wake lock; voice recognition remains active during music playback. Android permissions and Samsung battery settings are required."

for rel_path, content in files.items():
    full_path = BASE / rel_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    full_path.write_text(content, encoding="utf-8")

print("Jarvis Android v2.3 project files created successfully.")
