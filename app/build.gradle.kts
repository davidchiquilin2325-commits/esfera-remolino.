plugins { id("com.android.application") }

android {
    namespace = "es.diazrevaliente.esfera.remolino"
    compileSdk = 35
    defaultConfig {
        applicationId = "es.diazrevaliente.esfera.remolino"
        minSdk = 34          // Wear OS 5 (Pixel Watch 3)
        targetSdk = 34
        versionCode = 1
        versionName = "1.0"
    }
    buildTypes {
        release {
            isMinifyEnabled = false
            signingConfig = signingConfigs.getByName("debug")
        }
    }
}
