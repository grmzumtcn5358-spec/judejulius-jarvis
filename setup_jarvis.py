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
        maven { url = uri("https://jitpack.io") }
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

    val ghRunNumber = System.getenv("GITHUB_RUN_NUMBER")?.toIntOrNull() ?: 0

    defaultConfig {
        applicationId = "com.jarvis.assistant"
        minSdk = 26
        targetSdk = 34
        versionCode = 10 + ghRunNumber
        versionName = "2.10.$ghRunNumber"
    }

    signingConfigs {
        getByName("debug") {
            val fixedKeystore = file("${System.getProperty("user.home")}/.android/debug.keystore")
            if (fixedKeystore.exists()) {
                storeFile = fixedKeystore
                storePassword = "android"
                keyAlias = "androiddebugkey"
                keyPassword = "android"
            }
        }
    }

    buildTypes {
        debug {
            signingConfig = signingConfigs.getByName("debug")
        }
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
    implementation("com.github.k2-fsa:sherpa-onnx:v2.0.1") {
        // The AAR already packages the JVM API classes; exclude the duplicate JAR.
        exclude(group = "com.github.k2-fsa.sherpa-onnx", module = "sherpa-onnx-jvm")
    }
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
    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED" />
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <uses-permission android:name="android.permission.ACCESS_WIFI_STATE" />
    <uses-permission android:name="android.permission.CHANGE_WIFI_STATE" />
    <uses-permission android:name="android.permission.WAKE_LOCK" />
    <uses-permission android:name="android.permission.DISABLE_KEYGUARD" />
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

        <receiver
            android:name=".BootReceiver"
            android:enabled="true"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.BOOT_COMPLETED" />
                <action android:name="android.intent.action.LOCKED_BOOT_COMPLETED" />
            </intent-filter>
        </receiver>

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
            android:text="JARVİS DİNLEMEYİ DURDUR"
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
            android:layout_marginBottom="10dp"
            android:background="@drawable/bg_jarvis_card"
            android:text="TAM YETKİ İZİNLERİNİ AÇ"
            android:textColor="#7D94AA"
            android:textSize="13sp" />

        <androidx.appcompat.widget.AppCompatButton
            android:id="@+id/btnAiSettings"
            android:layout_width="match_parent"
            android:layout_height="48dp"
            android:background="@drawable/bg_jarvis_card"
            android:text="YAPAY ZEKA (GEMİNİ) ANAHTARI"
            android:textColor="#24B4E0"
            android:textSize="13sp" />

    </LinearLayout>
</ScrollView>
"""

files["app/src/main/java/com/jarvis/assistant/BootReceiver.kt"] = """package com.jarvis.assistant

import android.Manifest
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import androidx.core.content.ContextCompat

class BootReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent?) {
        val action = intent?.action ?: return
        if (action == Intent.ACTION_BOOT_COMPLETED || action == Intent.ACTION_LOCKED_BOOT_COMPLETED) {
            if (ContextCompat.checkSelfPermission(context, Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) {
                try {
                    ContextCompat.startForegroundService(context, Intent(context, JarvisAssistantService::class.java))
                } catch (_: Exception) {
                }
            }
        }
    }
}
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
        textSize = 32f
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
        val cy = h / 2f - 60f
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

        canvas.drawText("J.A.R.V.I.S.", cx, cy + baseRadius + 105f, titlePaint)
        drawMultilineStatus(canvas, statusText, cx, cy + baseRadius + 165f, w * 0.85f)
    }

    private fun drawMultilineStatus(canvas: Canvas, text: String, cx: Float, startY: Float, maxWidth: Float) {
        val words = text.split(" ")
        val lines = mutableListOf<String>()
        var current = ""
        for (word in words) {
            val test = if (current.isEmpty()) word else "$current $word"
            if (statusPaint.measureText(test) <= maxWidth) {
                current = test
            } else {
                if (current.isNotEmpty()) lines.add(current)
                current = word
            }
        }
        if (current.isNotEmpty()) lines.add(current)

        var y = startY
        for (line in lines.take(4)) {
            canvas.drawText(line, cx, y, statusPaint)
            y += 42f
        }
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
            @Suppress("DEPRECATION")
            val flags = WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE or
                WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN or
                WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON or
                WindowManager.LayoutParams.FLAG_SHOW_WHEN_LOCKED or
                WindowManager.LayoutParams.FLAG_TURN_SCREEN_ON

            val params = WindowManager.LayoutParams(
                WindowManager.LayoutParams.MATCH_PARENT,
                WindowManager.LayoutParams.MATCH_PARENT,
                type,
                flags,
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
        handler.removeCallbacksAndMessages(null)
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

files["app/src/main/java/com/jarvis/assistant/JarvisAssistantService.kt"] = r"""package com.jarvis.assistant

import android.app.*
import android.content.Context
import android.content.Intent
import android.content.pm.ServiceInfo
import android.hardware.camera2.CameraManager
import android.media.AudioManager
import android.os.*
import android.provider.Settings
import android.speech.RecognitionListener
import android.speech.RecognizerIntent
import android.speech.SpeechRecognizer
import android.speech.tts.TextToSpeech
import android.speech.tts.UtteranceProgressListener
import android.view.KeyEvent
import androidx.core.app.NotificationCompat
import org.json.JSONArray
import org.json.JSONObject
import java.io.OutputStreamWriter
import java.net.HttpURLConnection
import java.net.URL
import java.text.SimpleDateFormat
import java.util.*
import kotlin.concurrent.thread

class JarvisAssistantService : Service(), TextToSpeech.OnInitListener {

    companion object {
        const val CHANNEL_ID = "jarvis_assistant_channel"
        const val ACTION_TEST_OVERLAY = "com.jarvis.assistant.TEST_OVERLAY"
        const val ACTION_SPEAK_WHATSAPP = "com.jarvis.assistant.SPEAK_WHATSAPP"
        const val EXTRA_TEXT = "extra_text"
        const val PREFS_NAME = "jarvis_prefs"
        const val KEY_GEMINI_API = "gemini_api_key"
        var isRunning = false
    }

    private lateinit var overlayManager: JarvisOverlayManager
    private var tts: TextToSpeech? = null
    private var speechRecognizer: SpeechRecognizer? = null
    private var wakeWordEngine: JarvisWakeWordEngine? = null
    private var cpuWakeLock: PowerManager.WakeLock? = null
    private var screenWakeLock: PowerManager.WakeLock? = null
    private val handler = Handler(Looper.getMainLooper())
    private val chatHistory = mutableListOf<Pair<String, String>>()
    @Volatile private var awaitingCommand = false
    @Volatile private var isSpeaking = false
    @Volatile private var hideOverlayAfterSpeech = false
    private var ttsReady = false
    private var musicWasPlayingBeforeWake = false

    override fun onCreate() {
        super.onCreate()
        isRunning = true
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
            .setContentText("Çevrimdışı Jarvis uyandırma kelimesi bekleniyor")
            .setSmallIcon(R.drawable.ic_jarvis_logo)
            .setOngoing(true)
            .build()
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            startForeground(1001, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_MICROPHONE)
        } else startForeground(1001, notification)

        initCommandRecognizer()
        startWakeWordMonitoring()
    }

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        when (intent?.action) {
            ACTION_TEST_OVERLAY -> {
                vibratePulse()
                overlayManager.show("J.A.R.V.I.S. SİSTEMİ HAZIR EFENDİM")
                speak("Sistemler aktif, sizi dinliyorum efendim.", resumeListeningAfter = true, hideAfter = true)
            }
            ACTION_SPEAK_WHATSAPP -> {
                val msg = intent.getStringExtra(EXTRA_TEXT) ?: return START_STICKY
                speak(msg, resumeListeningAfter = true, hideAfter = false)
            }
        }
        return START_STICKY
    }

    override fun onInit(status: Int) {
        if (status == TextToSpeech.SUCCESS) {
            tts?.language = Locale("tr", "TR")
            tts?.setOnUtteranceProgressListener(object : UtteranceProgressListener() {
                override fun onStart(utteranceId: String?) { isSpeaking = true }
                override fun onDone(utteranceId: String?) {
                    handler.post {
                        isSpeaking = false
                        if (hideOverlayAfterSpeech && !awaitingCommand) {
                            hideOverlayAfterSpeech = false
                            overlayManager.hide(1100L)
                        }
                        if (utteranceId == "RESUME_LISTEN" && isRunning) {
                            if (awaitingCommand) startCommandListening()
                            else {
                                resumeMusicAfterReply()
                                startWakeWordMonitoring()
                            }
                        }
                    }
                }
                @Deprecated("Deprecated in Java")
                override fun onError(utteranceId: String?) {
                    handler.post {
                        isSpeaking = false
                        if (hideOverlayAfterSpeech && !awaitingCommand) {
                            hideOverlayAfterSpeech = false
                            overlayManager.hide(1100L)
                        }
                        if (utteranceId == "RESUME_LISTEN" && isRunning) {
                            if (awaitingCommand) startCommandListening()
                            else {
                                resumeMusicAfterReply()
                                startWakeWordMonitoring()
                            }
                        }
                    }
                }
            })
            ttsReady = true
        }
    }

    private fun speak(text: String, resumeListeningAfter: Boolean = true, hideAfter: Boolean = false) {
        hideOverlayAfterSpeech = hideAfter
        if (!ttsReady) {
            if (hideAfter && !awaitingCommand) overlayManager.hide(2000L)
            if (resumeListeningAfter && isRunning) handler.postDelayed({
                if (awaitingCommand) startCommandListening() else {
                    resumeMusicAfterReply()
                    startWakeWordMonitoring()
                }
            }, 1200L)
            return
        }
        isSpeaking = true
        try { wakeWordEngine?.stop() } catch (_: Exception) { }
        try { speechRecognizer?.cancel() } catch (_: Exception) { }
        val uid = if (resumeListeningAfter) "RESUME_LISTEN" else "NO_RESUME"
        tts?.speak(text, TextToSpeech.QUEUE_FLUSH, null, uid)
    }

    private fun startWakeWordMonitoring() {
        if (!isRunning || isSpeaking || awaitingCommand) return
        if (wakeWordEngine == null) {
            wakeWordEngine = JarvisWakeWordEngine(
                this,
                onWakeWord = { handler.post { onWakeWordDetected() } },
                onError = { message -> handler.post {
                    overlayManager.show("UYANDIRMA HATASI: $message")
                    overlayManager.updateStatus("Mikrofon ve model başlatılamadı")
                    handler.postDelayed({ if (isRunning && !awaitingCommand) startWakeWordMonitoring() }, 5000L)
                } }
            )
        }
        wakeWordEngine?.start()
    }

    private fun wakeScreenForLockMode() {
        try {
            val pm = getSystemService(Context.POWER_SERVICE) as PowerManager
            if (!pm.isInteractive) {
                @Suppress("DEPRECATION")
                val wl = pm.newWakeLock(
                    PowerManager.SCREEN_BRIGHT_WAKE_LOCK or PowerManager.ACQUIRE_CAUSES_WAKEUP,
                    "Jarvis:ScreenWake"
                )
                wl.setReferenceCounted(false)
                wl.acquire(12000L)
                screenWakeLock = wl
            }
        } catch (_: Exception) { }
    }

    private fun onWakeWordDetected() {
        if (!isRunning || awaitingCommand) return
        wakeWordEngine?.stop()
        awaitingCommand = true
        wakeScreenForLockMode()
        musicWasPlayingBeforeWake = isMusicPlaying()
        if (musicWasPlayingBeforeWake) sendMediaKey(KeyEvent.KEYCODE_MEDIA_PAUSE)
        vibratePulse()
        overlayManager.show("SİZİ DİNLİYORUM EFENDİM...")
        speak("Buyurun efendim.", resumeListeningAfter = true, hideAfter = false)
    }

    private fun initCommandRecognizer() {
        if (!SpeechRecognizer.isRecognitionAvailable(this)) return
        try {
            speechRecognizer?.destroy()
            speechRecognizer = SpeechRecognizer.createSpeechRecognizer(this).apply {
                setRecognitionListener(object : RecognitionListener {
                    override fun onReadyForSpeech(params: Bundle?) { overlayManager.updateStatus("KOMUTUNUZU DİNLİYORUM...") }
                    override fun onBeginningOfSpeech() { }
                    override fun onRmsChanged(rmsdB: Float) { }
                    override fun onBufferReceived(buffer: ByteArray?) { }
                    override fun onEndOfSpeech() { }
                    override fun onError(error: Int) {
                        if (!isRunning || isSpeaking) return
                        if (awaitingCommand) {
                            awaitingCommand = false
                            speak("Komutunuzu anlayamadım efendim.", resumeListeningAfter = true, hideAfter = true)
                        }
                    }
                    override fun onResults(results: Bundle?) {
                        if (!isRunning || isSpeaking) return
                        val matches = results?.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)
                        val spoken = matches?.firstOrNull()?.lowercase(Locale("tr", "TR")) ?: ""
                        if (awaitingCommand) {
                            awaitingCommand = false
                            if (spoken.isBlank() || isSelfEcho(spoken)) {
                                speak("Komutunuzu anlayamadım efendim.", resumeListeningAfter = true, hideAfter = true)
                            } else {
                                overlayManager.updateStatus(spoken.uppercase(Locale("tr", "TR")))
                                executeCommand(spoken)
                            }
                        }
                    }
                    override fun onPartialResults(partialResults: Bundle?) {
                        if (!awaitingCommand || isSpeaking) return
                        val spoken = partialResults?.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION)?.firstOrNull().orEmpty()
                        if (spoken.isNotBlank()) overlayManager.updateStatus(spoken.uppercase(Locale("tr", "TR")))
                    }
                    override fun onEvent(eventType: Int, params: Bundle?) { }
                })
            }
        } catch (_: Exception) { speechRecognizer = null }
    }

    private fun startCommandListening() {
        if (!isRunning || !awaitingCommand || isSpeaking) return
        val recognizer = speechRecognizer ?: run {
            awaitingCommand = false
            speak("Ses tanıma servisi kullanılamıyor efendim.", resumeListeningAfter = true, hideAfter = true)
            return
        }
        val intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).apply {
            putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
            putExtra(RecognizerIntent.EXTRA_LANGUAGE, "tr-TR")
            putExtra(RecognizerIntent.EXTRA_PARTIAL_RESULTS, true)
            putExtra(RecognizerIntent.EXTRA_MAX_RESULTS, 1)
            putExtra(RecognizerIntent.EXTRA_SPEECH_INPUT_COMPLETE_SILENCE_LENGTH_MILLIS, 750L)
            putExtra(RecognizerIntent.EXTRA_SPEECH_INPUT_POSSIBLY_COMPLETE_SILENCE_LENGTH_MILLIS, 500L)
        }
        try { recognizer.startListening(intent) }
        catch (_: Exception) {
            awaitingCommand = false
            speak("Komut dinleme başlatılamadı efendim.", resumeListeningAfter = true, hideAfter = true)
        }
    }

    private fun vibratePulse() {
        try {
            val v = getSystemService(Context.VIBRATOR_SERVICE) as Vibrator
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) v.vibrate(VibrationEffect.createOneShot(45L, VibrationEffect.DEFAULT_AMPLITUDE))
            else { @Suppress("DEPRECATION") v.vibrate(45L) }
        } catch (_: Exception) { }
    }

    private fun isMusicPlaying(): Boolean = try {
        (getSystemService(Context.AUDIO_SERVICE) as AudioManager).isMusicActive
    } catch (_: Exception) { false }

    private fun resumeMusicAfterReply() {
        if (musicWasPlayingBeforeWake) {
            musicWasPlayingBeforeWake = false
            handler.postDelayed({ sendMediaKey(KeyEvent.KEYCODE_MEDIA_PLAY) }, 250L)
        }
    }

    private fun isSelfEcho(text: String): Boolean {
        val clean = text.trim()
        return clean == "efendim" || clean == "buyurun" || clean == "buyurun efendim" || clean.contains("komut alındı") || clean.contains("sizi dinliyorum")
    }

    private fun isDeviceLocked(): Boolean {
        val km = getSystemService(Context.KEYGUARD_SERVICE) as KeyguardManager
        return km.isKeyguardLocked
    }

    override fun onDestroy() {
        isRunning = false
        handler.removeCallbacksAndMessages(null)
        try { wakeWordEngine?.stop() } catch (_: Exception) { }
        wakeWordEngine = null
        try { speechRecognizer?.cancel() } catch (_: Exception) { }
        try { speechRecognizer?.destroy() } catch (_: Exception) { }
        speechRecognizer = null
        try { cpuWakeLock?.let { if (it.isHeld) it.release() } } catch (_: Exception) { }
        cpuWakeLock = null
        try { screenWakeLock?.let { if (it.isHeld) it.release() } } catch (_: Exception) { }
        screenWakeLock = null
        try { tts?.shutdown() } catch (_: Exception) { }
        overlayManager.hide()
        super.onDestroy()
    }

    private fun executeCommand(cmd: String) {
        val audio = getSystemService(Context.AUDIO_SERVICE) as AudioManager
        when {
            cmd.contains("dinlemeyi durdur") || cmd.contains("uyku modu") || cmd.contains("kendini kapat") -> {
                speak("Uyku moduna geçiyorum efendim.", resumeListeningAfter = false, hideAfter = true)
                handler.postDelayed({ stopSelf() }, 1800L)
            }
            cmd.contains("saat") -> {
                val time = SimpleDateFormat("HH:mm", Locale("tr", "TR")).format(Date())
                speak("Saat $time efendim.", hideAfter = true)
            }
            cmd.contains("tarih") || cmd.contains("bugün ayın kaçı") -> {
                val date = SimpleDateFormat("dd MMMM yyyy, EEEE", Locale("tr", "TR")).format(Date())
                speak("Bugün $date efendim.", hideAfter = true)
            }
            cmd.contains("pil") || cmd.contains("şarj") -> {
                val bm = getSystemService(Context.BATTERY_SERVICE) as BatteryManager
                speak("Pil seviyesi yüzde ${bm.getIntProperty(BatteryManager.BATTERY_PROPERTY_CAPACITY)} efendim.", hideAfter = true)
            }
            cmd.contains("depolama") || cmd.contains("hafıza") -> {
                val stat = StatFs(Environment.getDataDirectory().path)
                val freeGb = stat.availableBytes / (1024.0 * 1024.0 * 1024.0)
                speak(String.format(Locale("tr", "TR"), "%.1f gigabayt boş alan var efendim.", freeGb), hideAfter = true)
            }
            cmd.contains("wild rift") || cmd.contains("wildrift") || cmd.contains("vadi") || cmd.contains("lol aç") -> {
                openWildRift()
            }
            (cmd.contains("samsung music") || cmd.contains("samsung müzik") || cmd.contains("müzik uygulaması") || cmd.contains("müzik çalar") || cmd == "müzik aç" || cmd == "müziği aç") -> {
                openSamsungMusic()
            }
            (cmd.contains("sonraki şarkı") || cmd.contains("sonraki müzik") || cmd.contains("diğer şarkı") || cmd.contains("şarkıyı geç")) -> {
                sendMediaKey(KeyEvent.KEYCODE_MEDIA_NEXT); speak("Sonraki şarkıya geçiyorum efendim.", hideAfter = true)
            }
            (cmd.contains("önceki şarkı") || cmd.contains("önceki müzik")) -> {
                sendMediaKey(KeyEvent.KEYCODE_MEDIA_PREVIOUS); speak("Önceki şarkıya dönüyorum efendim.", hideAfter = true)
            }
            (cmd.contains("müziği durdur") || cmd.contains("müzik durdur") || cmd.contains("şarkıyı durdur") || cmd.contains("müziği kapat")) -> {
                musicWasPlayingBeforeWake = false
                speak("Müziği durdurdum efendim.", hideAfter = true)
            }
            (cmd.contains("müziği devam") || cmd.contains("müziği sürdür") || cmd.contains("müziği oynat") || cmd.contains("müzik çal") || cmd.contains("şarkı çal")) -> {
                sendMediaKey(KeyEvent.KEYCODE_MEDIA_PLAY); musicWasPlayingBeforeWake = false
                speak("Müziği başlatıyorum efendim.", hideAfter = true)
            }
            (cmd.contains("müzik dosyalar") || cmd.contains("müziklerimi göster") || cmd.contains("müzik klasörü")) -> openSamsungMusic()
            cmd.contains("whatsapp") -> { launchAppWithLockCheck("com.whatsapp", "WhatsApp") }
            cmd.contains("youtube") -> { launchAppWithLockCheck("com.google.android.youtube", "YouTube") }
            cmd.contains("ayarlar") -> {
                startActivity(Intent(Settings.ACTION_SETTINGS).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))
                speak("Ayarlar açılıyor efendim.", hideAfter = true)
            }
            cmd.contains("wifi") || cmd.contains("internet") -> {
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) startActivity(Intent(Settings.Panel.ACTION_WIFI).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))
                else startActivity(Intent(Settings.ACTION_WIFI_SETTINGS).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))
                speak("Wi-Fi paneli açıldı efendim.", hideAfter = true)
            }
            cmd.contains("ses") && (cmd.contains("aç") || cmd.contains("yükselt") || cmd.contains("artır")) -> {
                audio.adjustStreamVolume(AudioManager.STREAM_MUSIC, AudioManager.ADJUST_RAISE, AudioManager.FLAG_SHOW_UI)
                speak("Ses yükseltildi efendim.", hideAfter = true)
            }
            cmd.contains("ses") && (cmd.contains("kıs") || cmd.contains("azalt")) -> {
                audio.adjustStreamVolume(AudioManager.STREAM_MUSIC, AudioManager.ADJUST_LOWER, AudioManager.FLAG_SHOW_UI)
                speak("Ses kısıldı efendim.", hideAfter = true)
            }
            cmd.contains("fener") && (cmd.contains("aç") || cmd.contains("yak")) -> { setTorch(true); speak("El feneri açıldı efendim.", hideAfter = true) }
            cmd.contains("fener") && cmd.contains("kapat") -> { setTorch(false); speak("El feneri kapatıldı efendim.", hideAfter = true) }
            cmd.contains("kilitle") || (cmd.contains("ekran") && cmd.contains("kapat")) -> {
                val ok = JarvisAccessibilityService.instance?.lockScreen() == true
                if (ok) {
                    speak("Ekranı kilitliyorum efendim.", hideAfter = true)
                } else {
                    speak("Ekran kilitleme için erişilebilirlik iznini açmalısınız efendim.", hideAfter = true)
                    try {
                        startActivity(Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK))
                    } catch (_: Exception) { }
                }
            }
            cmd.contains("ekran görüntüsü") -> {
                val ok = JarvisAccessibilityService.instance?.takeScreenshot() == true
                speak(if (ok) "Ekran görüntüsü alındı efendim." else "Erişilebilirlik izni gerekli efendim.", hideAfter = true)
            }
            cmd.contains("ana ekran") -> { JarvisAccessibilityService.instance?.goHome(); speak("Ana ekrana dönüldü efendim.", hideAfter = true) }
            cmd.contains("bildirim") -> { JarvisAccessibilityService.instance?.openNotifications(); speak("Bildirimler açılıyor efendim.", hideAfter = true) }
            cmd.contains("kapat") || cmd.contains("gizle") -> speak("Görüşmek üzere efendim.", hideAfter = true)
            cmd.endsWith(" aç") || cmd.endsWith(" başlat") -> {
                val appQuery = cmd.removeSuffix(" aç").removeSuffix(" başlat").trim()
                if (!launchAppByLabel(appQuery)) askGemini(cmd)
            }
            else -> askGemini(cmd)
        }
    }

    private fun openWildRift() {
        val candidates = listOf(
            "com.riotgames.league.wildrift",
            "com.riotgames.league.wildrifttw",
            "com.riotgames.league.wildriftvn"
        )
        for (pkg in candidates) {
            val intent = packageManager.getLaunchIntentForPackage(pkg)
            if (intent != null) {
                intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                startActivity(intent)
                val msg = if (isDeviceLocked()) "Wild Rift hazırlanıyor, ekran kilidini açın efendim." else "Wild Rift açılıyor efendim."
                speak(msg, hideAfter = true)
                return
            }
        }
        if (!launchAppByLabel("wild rift") && !launchAppByLabel("wildrift")) {
            speak("Telefonunuzda Wild Rift oyunu bulunamadı efendim.", hideAfter = true)
        }
    }

    private fun launchAppWithLockCheck(pkg: String, appName: String) {
        val intent = packageManager.getLaunchIntentForPackage(pkg)
        if (intent != null) {
            intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            startActivity(intent)
            val msg = if (isDeviceLocked()) "$appName hazır, görmek için kilidi açın efendim." else "$appName açılıyor efendim."
            speak(msg, hideAfter = true)
        } else {
            speak("$appName bulunamadı efendim.", hideAfter = true)
        }
    }

    private fun launchAppByLabel(query: String): Boolean {
        if (query.isBlank()) return false
        val q = query.lowercase(Locale("tr", "TR"))
        return try {
            val apps = packageManager.getInstalledApplications(0)
            for (app in apps) {
                val label = packageManager.getApplicationLabel(app).toString().lowercase(Locale("tr", "TR"))
                if (label.contains(q) || app.packageName.lowercase(Locale.US).contains(q.replace(" ", ""))) {
                    val launch = packageManager.getLaunchIntentForPackage(app.packageName)
                    if (launch != null) {
                        launch.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                        startActivity(launch)
                        val msg = if (isDeviceLocked()) "$label hazır, görmek için kilidi açın efendim." else "$label açılıyor efendim."
                        speak(msg, hideAfter = true)
                        return true
                    }
                }
            }
            false
        } catch (_: Exception) {
            false
        }
    }

    private fun askGemini(userMessage: String) {
        val prefs = getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        val apiKey = prefs.getString(KEY_GEMINI_API, "")?.trim().orEmpty()
        if (apiKey.isEmpty()) {
            val offlineReply = when {
                userMessage.contains("nasılsın") || userMessage.contains("naber") ->
                    "Tüm sistemlerim çalışıyor efendim, siz nasılsınız?"
                userMessage.contains("kimsin") || userMessage.contains("adın ne") ->
                    "Ben J.A.R.V.I.S., kişisel yapay zeka asistanınızım efendim."
                userMessage.contains("teşekkür") || userMessage.contains("sağ ol") ->
                    "Rica ederim efendim, her zaman hazırım."
                else ->
                    "Yapay zeka sohbeti için ana ekrandan Gemini API anahtarınızı ekleyin efendim."
            }
            overlayManager.updateStatus(offlineReply)
            speak(offlineReply, hideAfter = true)
            return
        }

        overlayManager.updateStatus("DÜŞÜNÜYORUM EFENDİM...")
        thread(name = "Jarvis-Gemini") {
            try {
                val contents = JSONArray()
                for ((role, text) in chatHistory.takeLast(8)) {
                    contents.put(JSONObject().apply {
                        put("role", role)
                        put("parts", JSONArray().put(JSONObject().put("text", text)))
                    })
                }
                contents.put(JSONObject().apply {
                    put("role", "user")
                    put("parts", JSONArray().put(JSONObject().put("text", userMessage)))
                })

                val payload = JSONObject().apply {
                    put("system_instruction", JSONObject().put("parts", JSONArray().put(
                        JSONObject().put("text", "Sen J.A.R.V.I.S. adında, kullanıcıya 'efendim' diye hitap eden zeki, samimi ve kısa-öz cevaplar veren Türkçe yapay zeka asistanısın. Cevapların sesli okunacağı için 1-3 cümleyle net ve doğal konuş; markdown, yıldız veya madde işareti kullanma.")
                    )))
                    put("contents", contents)
                }.toString()

                val models = listOf("gemini-3.8-flash", "gemini-flash-latest", "gemini-3.5-flash-lite")
                var lastCode = 0
                var lastErr = ""
                var replyText: String? = null

                for (model in models) {
                    val url = URL("https://generativelanguage.googleapis.com/v1beta/models/$model:generateContent")
                    val conn = (url.openConnection() as HttpURLConnection).apply {
                        requestMethod = "POST"
                        setRequestProperty("Content-Type", "application/json; charset=UTF-8")
                        setRequestProperty("x-goog-api-key", apiKey)
                        connectTimeout = 10000
                        readTimeout = 15000
                        doOutput = true
                    }
                    OutputStreamWriter(conn.outputStream, Charsets.UTF_8).use { it.write(payload) }
                    lastCode = conn.responseCode
                    val stream = if (lastCode in 200..299) conn.inputStream else conn.errorStream
                    val body = stream?.bufferedReader(Charsets.UTF_8)?.readText().orEmpty()
                    if (lastCode in 200..299) {
                        val json = JSONObject(body)
                        replyText = json.getJSONArray("candidates")
                            .getJSONObject(0)
                            .getJSONObject("content")
                            .getJSONArray("parts")
                            .getJSONObject(0)
                            .getString("text")
                            .replace("*", "")
                            .trim()
                        break
                    } else {
                        lastErr = try {
                            JSONObject(body).optJSONObject("error")?.optString("message").orEmpty()
                        } catch (_: Exception) { "" }
                        if (lastCode != 404 && lastCode != 503) break
                    }
                }

                if (replyText == null) {
                    handler.post {
                        val shortErr = if (lastErr.isNotBlank()) "HATA $lastCode: ${lastErr.take(80)}" else "HATA $lastCode"
                        overlayManager.updateStatus(shortErr)
                        speak("Yapay zeka bağlantısında sorun oluştu efendim. Hata kodu $lastCode.", hideAfter = true)
                    }
                    return@thread
                }

                chatHistory.add("user" to userMessage)
                chatHistory.add("model" to replyText)
                if (chatHistory.size > 16) {
                    chatHistory.removeAt(0)
                    chatHistory.removeAt(0)
                }

                handler.post {
                    overlayManager.updateStatus(replyText)
                    speak(replyText, hideAfter = true)
                }
            } catch (e: Exception) {
                handler.post {
                    val errMsg = "Bağlantı hatası: ${e.javaClass.simpleName}"
                    overlayManager.updateStatus(errMsg)
                    speak("İnternet bağlantısı sağlanamadı efendim.", hideAfter = true)
                }
            }
        }
    }

    private fun openSamsungMusic() {
        val packages = listOf("com.sec.android.app.music", "com.samsung.android.app.music")
        val launch = packages.firstNotNullOfOrNull { packageName -> packageManager.getLaunchIntentForPackage(packageName) }
        if (launch != null) {
            launch.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK); startActivity(launch)
            speak("Samsung Music açılıyor efendim.", hideAfter = true)
        } else speak("Samsung Music bulunamadı. Uygulamanın telefonda yüklü olduğundan emin olun efendim.", hideAfter = true)
    }

    private fun sendMediaKey(keyCode: Int) {
        try {
            val audio = getSystemService(Context.AUDIO_SERVICE) as AudioManager
            audio.dispatchMediaKeyEvent(KeyEvent(KeyEvent.ACTION_DOWN, keyCode))
            audio.dispatchMediaKeyEvent(KeyEvent(KeyEvent.ACTION_UP, keyCode))
        } catch (_: Exception) { openSamsungMusic() }
    }

    private fun setTorch(enabled: Boolean) {
        try { val cam = getSystemService(Context.CAMERA_SERVICE) as CameraManager; val id = cam.cameraIdList.firstOrNull() ?: return; cam.setTorchMode(id, enabled) }
        catch (_: Exception) { }
    }

    private fun createNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(CHANNEL_ID, "J.A.R.V.I.S. Arka Plan Servisi", NotificationManager.IMPORTANCE_LOW)
            getSystemService(NotificationManager::class.java).createNotificationChannel(channel)
        }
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
import android.widget.EditText
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AlertDialog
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

    private var userManuallyStopped = false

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
        val btnAiSettings: Button = findViewById(R.id.btnAiSettings)

        tvDeviceModel.text = "${Build.MANUFACTURER.uppercase()} ${Build.MODEL.uppercase()}"

        btnToggleService.setOnClickListener {
            if (JarvisAssistantService.isRunning) {
                userManuallyStopped = true
                stopService(Intent(this, JarvisAssistantService::class.java))
                btnToggleService.text = "JARVİS DİNLEMEYİ BAŞLAT"
            } else {
                userManuallyStopped = false
                startJarvisService()
            }
        }

        btnTestOverlay.setOnClickListener {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M && !Settings.canDrawOverlays(this)) {
                openOverlayPermission()
            } else {
                userManuallyStopped = false
                val intent = Intent(this, JarvisAssistantService::class.java).apply {
                    action = JarvisAssistantService.ACTION_TEST_OVERLAY
                }
                ContextCompat.startForegroundService(this, intent)
                btnToggleService.text = "JARVİS DİNLEMEYİ DURDUR"
            }
        }

        btnPermissions.setOnClickListener {
            requestAllPrivilegedPermissions()
        }

        btnAiSettings.setOnClickListener {
            showGeminiKeyDialog()
        }

        if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) {
            if (!JarvisAssistantService.isRunning) {
                startJarvisService()
            }
        } else {
            requestRuntimePermissions()
        }
    }

    override fun onResume() {
        super.onResume()
        if (!userManuallyStopped && !JarvisAssistantService.isRunning &&
            ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED
        ) {
            startJarvisService()
        }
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

    override fun onRequestPermissionsResult(requestCode: Int, permissions: Array<out String>, grantResults: IntArray) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults)
        if (requestCode == 101 && ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) {
            if (!userManuallyStopped && !JarvisAssistantService.isRunning) {
                startJarvisService()
            }
        }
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

    private fun showGeminiKeyDialog() {
        val prefs = getSharedPreferences(JarvisAssistantService.PREFS_NAME, Context.MODE_PRIVATE)
        val input = EditText(this).apply {
            hint = "AIzaSy... Gemini API Anahtarı"
            setText(prefs.getString(JarvisAssistantService.KEY_GEMINI_API, ""))
            setPadding(48, 32, 48, 32)
        }
        AlertDialog.Builder(this)
            .setTitle("Yapay Zeka (Gemini) Anahtarı")
            .setMessage("Sesli sohbet için Google AI Studio'dan aldığınız ücretsiz Gemini API anahtarını yapıştırın.")
            .setView(input)
            .setPositiveButton("Kaydet") { _, _ ->
                prefs.edit().putString(JarvisAssistantService.KEY_GEMINI_API, input.text.toString().trim()).apply()
                Toast.makeText(this, "Gemini API anahtarı kaydedildi", Toast.LENGTH_SHORT).show()
            }
            .setNegativeButton("İptal", null)
            .show()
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

files["app/src/main/java/com/jarvis/assistant/JarvisWakeWordEngine.kt"] = r"""package com.jarvis.assistant

import android.content.Context
import android.media.AudioFormat
import android.media.AudioRecord
import android.media.MediaRecorder
import android.util.Log
import com.k2fsa.sherpa.onnx.FeatureConfig
import com.k2fsa.sherpa.onnx.KeywordSpotter
import com.k2fsa.sherpa.onnx.KeywordSpotterConfig
import com.k2fsa.sherpa.onnx.OnlineModelConfig
import com.k2fsa.sherpa.onnx.OnlineTransducerModelConfig
import com.k2fsa.sherpa.onnx.OnlineStream
import kotlin.concurrent.thread

/** On-device English wake-word detector. Command recognition is deliberately handled separately. */
class JarvisWakeWordEngine(
    context: Context,
    private val onWakeWord: () -> Unit,
    private val onError: (String) -> Unit
) {
    companion object {
        private const val TAG = "JarvisWakeWord"
        private const val SAMPLE_RATE = 16000
        private const val MODEL_DIR = "sherpa-onnx-kws-zipformer-gigaspeech-3.3M-2024-01-01"
    }

    private val appContext = context.applicationContext
    @Volatile private var running = false
    @Volatile private var audioRecord: AudioRecord? = null
    private var worker: Thread? = null

    fun start() {
        if (running) return
        Log.i(TAG, "Starting offline JARVIS keyword spotter")
        running = true
        worker = thread(name = "Jarvis-KWS", start = true) {
            var spotter: KeywordSpotter? = null
            var stream: OnlineStream? = null
            var recorder: AudioRecord? = null
            try {
                val modelConfig = OnlineModelConfig(
                    transducer = OnlineTransducerModelConfig(
                        encoder = "$MODEL_DIR/encoder-epoch-12-avg-2-chunk-16-left-64.int8.onnx",
                        decoder = "$MODEL_DIR/decoder-epoch-12-avg-2-chunk-16-left-64.onnx",
                        joiner = "$MODEL_DIR/joiner-epoch-12-avg-2-chunk-16-left-64.int8.onnx"
                    ),
                    tokens = "$MODEL_DIR/tokens.txt",
                    modelType = "zipformer2",
                    numThreads = 2,
                    provider = "cpu"
                )
                val config = KeywordSpotterConfig(
                    featConfig = FeatureConfig(sampleRate = SAMPLE_RATE, featureDim = 80),
                    modelConfig = modelConfig,
                    keywordsFile = "$MODEL_DIR/keywords.txt",
                    keywordsScore = 2.0f,
                    keywordsThreshold = 0.15f,
                    numTrailingBlanks = 2
                )
                spotter = KeywordSpotter(assetManager = appContext.assets, config = config)
                stream = spotter.createStream()
                Log.i(TAG, "KeywordSpotter and JARVIS keyword stream initialized")

                val minBuffer = AudioRecord.getMinBufferSize(
                    SAMPLE_RATE, AudioFormat.CHANNEL_IN_MONO, AudioFormat.ENCODING_PCM_16BIT
                )
                if (minBuffer <= 0) error("AudioRecord buffer oluşturulamadı: $minBuffer")
                recorder = AudioRecord(
                    MediaRecorder.AudioSource.MIC,
                    SAMPLE_RATE,
                    AudioFormat.CHANNEL_IN_MONO,
                    AudioFormat.ENCODING_PCM_16BIT,
                    maxOf(minBuffer * 2, SAMPLE_RATE / 2)
                )
                if (recorder.state != AudioRecord.STATE_INITIALIZED) error("Mikrofon başlatılamadı")
                audioRecord = recorder
                recorder.startRecording()
                if (recorder.recordingState != AudioRecord.RECORDSTATE_RECORDING) {
                    error("AudioRecord kayıt durumuna geçemedi")
                }
                Log.i(TAG, "Microphone recording started at 16 kHz")

                val pcm = ShortArray(1600) // 100 ms at 16 kHz
                while (running) {
                    val count = recorder.read(pcm, 0, pcm.size)
                    if (count > 0) {
                        val samples = FloatArray(count) { pcm[it] / 32768.0f }
                        stream.acceptWaveform(samples, sampleRate = SAMPLE_RATE)
                        while (spotter.isReady(stream)) {
                            spotter.decode(stream)
                            val detected = spotter.getResult(stream).keyword
                            if (detected.isNotBlank()) {
                                Log.i(TAG, "Wake word detected: $detected")
                                spotter.reset(stream)
                                running = false
                                onWakeWord()
                                break
                            }
                        }
                    } else if (count < 0 && running) {
                        error("Mikrofon okuma hatası: $count")
                    }
                }
            } catch (t: Throwable) {
                Log.e(TAG, "Wake-word engine failed", t)
                if (running) onError(t.message ?: "Uyandırma motoru başlatılamadı")
            } finally {
                running = false
                try { recorder?.let { if (it.recordingState == AudioRecord.RECORDSTATE_RECORDING) it.stop() } } catch (_: Exception) { }
                try { recorder?.release() } catch (_: Exception) { }
                audioRecord = null
                try { stream?.release() } catch (_: Exception) { }
                try { spotter?.release() } catch (_: Exception) { }
            }
        }
    }

    fun stop() {
        running = false
        try {
            audioRecord?.let {
                if (it.recordingState == AudioRecord.RECORDSTATE_RECORDING) it.stop()
            }
        } catch (_: Exception) { }
    }
}
"""

files["README.md"] = "J.A.R.V.I.S. Android Project v2.10 - Auto-start voice listening, lock-screen wake & overlay, screen lock, Wild Rift launcher, and Gemini AI voice chat."

# Download the official KWS model and keep only files required at runtime.
import urllib.request, tarfile
model_archive = "sherpa-onnx-kws-zipformer-gigaspeech-3.3M-2024-01-01.tar.bz2"
model_url = "https://github.com/k2-fsa/sherpa-onnx/releases/download/kws-models/" + model_archive
model_root = BASE / "app/src/main/assets/sherpa-onnx-kws-zipformer-gigaspeech-3.3M-2024-01-01"
model_root.mkdir(parents=True, exist_ok=True)
archive_path = BASE / model_archive
if not (model_root / "encoder-epoch-12-avg-2-chunk-16-left-64.int8.onnx").exists():
    print("Downloading sherpa-onnx KWS model...")
    urllib.request.urlretrieve(model_url, archive_path)
    with tarfile.open(archive_path, "r:bz2") as archive:
        prefix = "sherpa-onnx-kws-zipformer-gigaspeech-3.3M-2024-01-01/"
        keep = {"encoder-epoch-12-avg-2-chunk-16-left-64.int8.onnx", "decoder-epoch-12-avg-2-chunk-16-left-64.onnx", "joiner-epoch-12-avg-2-chunk-16-left-64.int8.onnx", "tokens.txt"}
        for member in archive.getmembers():
            if member.name.startswith(prefix):
                name = member.name[len(prefix):]
                if name in keep:
                    source = archive.extractfile(member)
                    if source:
                        (model_root / name).write_bytes(source.read())
    archive_path.unlink(missing_ok=True)
(model_root / "keywords.txt").write_text("▁JA R VI S :2.0 #0.15 @JARVIS\n", encoding="utf-8")

for rel_path, content in files.items():
    full_path = BASE / rel_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    full_path.write_text(content, encoding="utf-8")

print("Jarvis Android v2.10 project files created successfully.")
