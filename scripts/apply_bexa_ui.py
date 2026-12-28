#!/usr/bin/env python3
from pathlib import Path

root = Path("app_pojavlauncher/src/main")
layout = root / "res/layout/fragment_launcher.xml"
layout.write_text("""<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:id="@+id/fragment_menu_main"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:background="@color/bexa_background"
    android:paddingStart="16dp"
    android:paddingEnd="16dp">

    <ScrollView
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:clipToPadding="false"
        android:fillViewport="false"
        android:overScrollMode="never">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical"
            android:paddingTop="22dp"
            android:paddingBottom="14dp">

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:gravity="center_vertical"
                android:orientation="horizontal">

                <TextView
                    android:layout_width="52dp"
                    android:layout_height="52dp"
                    android:background="@drawable/bexa_logo_tile"
                    android:gravity="center"
                    android:text="B"
                    android:textColor="@color/bexa_silver"
                    android:textSize="31sp"
                    android:textStyle="bold" />

                <LinearLayout
                    android:layout_width="0dp"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="12dp"
                    android:layout_weight="1"
                    android:orientation="vertical">

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="BEXA LAUNCHER"
                        android:textColor="@color/bexa_text"
                        android:textSize="19sp"
                        android:textStyle="bold" />

                    <TextView
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:layout_marginTop="2dp"
                        android:text="MINECRAFT JAVA EDITION"
                        android:textColor="@color/bexa_muted"
                        android:textSize="10sp"
                        android:letterSpacing="0.12" />
                </LinearLayout>

            </LinearLayout>

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="27dp"
                android:text="YOUR GAME"
                android:textColor="@color/bexa_muted"
                android:textSize="11sp"
                android:letterSpacing="0.14" />

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="10dp"
                android:background="@drawable/bexa_glass_card"
                android:orientation="vertical"
                android:padding="12dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Minecraft profile"
                    android:textColor="@color/bexa_muted"
                    android:textSize="12sp" />

                <com.kdt.mcgui.mcVersionSpinner
                    android:id="@+id/mc_version_spinner"
                    android:layout_width="match_parent"
                    android:layout_height="54dp"
                    android:background="@android:color/transparent"
                    android:drawableEnd="@drawable/spinner_arrow"
                    app:drawableEndSize="@dimen/padding_heavy"
                    app:drawableStartIntegerScaling="true"
                    app:drawableStartSize="@dimen/_36sdp"
                    app:drawableEndPadding="@dimen/_1sdp" />

                <ImageButton
                    android:id="@+id/edit_profile_button"
                    android:layout_width="44dp"
                    android:layout_height="44dp"
                    android:background="@drawable/bexa_icon_tile"
                    android:contentDescription="Edit selected profile"
                    android:src="@drawable/ic_edit_profile" />

                <com.kdt.mcgui.MineButton
                    android:id="@+id/play_button"
                    android:layout_width="match_parent"
                    android:layout_height="58dp"
                    android:layout_marginTop="12dp"
                    android:text="PLAY"
                    android:textAllCaps="true" />
            </LinearLayout>

            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginTop="25dp"
                android:text="QUICK ACCESS"
                android:textColor="@color/bexa_muted"
                android:textSize="11sp"
                android:letterSpacing="0.14" />

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="10dp"
                android:background="@drawable/bexa_glass_card"
                android:orientation="vertical"
                android:paddingStart="8dp"
                android:paddingEnd="8dp">

                <com.kdt.mcgui.LauncherMenuButton
                    android:id="@+id/news_button"
                    style="@style/LauncherMenuButton.Universal"
                    android:layout_width="match_parent"
                    android:drawableStart="@drawable/ic_menu_news"
                    android:text="News and updates"
                    android:textColor="@color/bexa_text" />

                <View
                    android:layout_width="match_parent"
                    android:layout_height="1dp"
                    android:background="@color/bexa_divider" />

                <com.kdt.mcgui.LauncherMenuButton
                    android:id="@+id/discord_button"
                    style="@style/LauncherMenuButton.Universal"
                    android:layout_width="match_parent"
                    android:drawableStart="@drawable/ic_discord"
                    android:text="Community"
                    android:textColor="@color/bexa_text" />

                <View
                    android:layout_width="match_parent"
                    android:layout_height="1dp"
                    android:background="@color/bexa_divider" />

                <com.kdt.mcgui.LauncherMenuButton
                    android:id="@+id/custom_control_button"
                    style="@style/LauncherMenuButton.Universal"
                    android:layout_width="match_parent"
                    android:drawableStart="@drawable/ic_menu_custom_controls"
                    android:text="Controls and layout"
                    android:textColor="@color/bexa_text" />

                <View
                    android:layout_width="match_parent"
                    android:layout_height="1dp"
                    android:background="@color/bexa_divider" />

                <com.kdt.mcgui.LauncherMenuButton
                    android:id="@+id/install_jar_button"
                    style="@style/LauncherMenuButton.Universal"
                    android:layout_width="match_parent"
                    android:drawableStart="@drawable/ic_menu_install_jar"
                    android:text="Install mod / JAR"
                    android:textColor="@color/bexa_text" />

                <View
                    android:layout_width="match_parent"
                    android:layout_height="1dp"
                    android:background="@color/bexa_divider" />

                <com.kdt.mcgui.LauncherMenuButton
                    android:id="@+id/share_logs_button"
                    style="@style/LauncherMenuButton.Universal"
                    android:layout_width="match_parent"
                    android:drawableStart="@android:drawable/ic_menu_share"
                    android:text="Share game logs"
                    android:textColor="@color/bexa_text" />

                <View
                    android:layout_width="match_parent"
                    android:layout_height="1dp"
                    android:background="@color/bexa_divider" />

                <com.kdt.mcgui.LauncherMenuButton
                    android:id="@+id/open_files_button"
                    style="@style/LauncherMenuButton.Universal"
                    android:layout_width="match_parent"
                    android:drawableStart="@drawable/ic_folder"
                    android:text="Game files"
                    android:textColor="@color/bexa_text" />
            </LinearLayout>

            <TextView
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="18dp"
                android:gravity="center"
                android:text="BEXA  •  BUILT FOR MINECRAFT JAVA"
                android:textColor="@color/bexa_muted"
                android:textSize="10sp"
                android:letterSpacing="0.08" />
        </LinearLayout>
    </ScrollView>
</LinearLayout>
""", encoding="utf-8")

colors = root / "res/values/colors.xml"
text = colors.read_text(encoding="utf-8")
if "bexa_background" not in text:
    text = text.replace("</resources>", """
    <color name="bexa_background">#0B0D10</color>
    <color name="bexa_card">#171B20</color>
    <color name="bexa_silver">#D7DCE2</color>
    <color name="bexa_text">#F4F6F8</color>
    <color name="bexa_muted">#929AA4</color>
    <color name="bexa_divider">#30363D</color>
</resources>""")
colors.write_text(text, encoding="utf-8")

drawables = {
"bexa_glass_card.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#E8171B20"/>
    <corners android:radius="18dp"/>
    <stroke android:width="1dp" android:color="#39434D"/>
</shape>""",
"bexa_logo_tile.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#20262D"/>
    <corners android:radius="15dp"/>
    <stroke android:width="1.5dp" android:color="#AEB7C1"/>
</shape>""",
"bexa_icon_tile.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#252B32"/>
    <corners android:radius="14dp"/>
    <stroke android:width="1dp" android:color="#46515C"/>
</shape>"""
}
drawable_dir = root / "res/drawable"
for name, content in drawables.items():
    (drawable_dir / name).write_text(content, encoding="utf-8")


# Restyle the existing mod-loader version browser without changing its Java IDs.
version_layout = root / "res/layout/fragment_mod_version_list.xml"
version_layout.write_text("""<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:background="@color/bexa_background"
    android:paddingStart="16dp"
    android:paddingEnd="16dp">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="18dp"
        android:text="‹  BACK"
        android:textColor="@color/bexa_silver"
        android:textSize="14sp"
        android:fontFamily="sans" />

    <TextView
        android:id="@+id/title_textview"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="10dp"
        android:text="VERSIONS"
        android:textColor="@color/bexa_text"
        android:textSize="30sp"
        android:textStyle="bold" />

    <TextView
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="4dp"
        android:layout_marginBottom="14dp"
        android:text="Choose a Minecraft version"
        android:textColor="@color/bexa_muted"
        android:textSize="13sp" />

    <View
        android:layout_width="match_parent"
        android:layout_height="1dp"
        android:background="@color/bexa_divider" />

    <ExpandableListView
        android:id="@+id/mod_dl_expandable_version_list"
        android:layout_width="match_parent"
        android:layout_height="0dp"
        android:layout_weight="1"
        android:layout_marginTop="10dp"
        android:divider="@android:color/transparent"
        android:dividerHeight="8dp"
        android:childDivider="@android:color/transparent"
        android:scrollbarThumbVertical="@color/bexa_silver"
        android:groupIndicator="@null"
        android:clipToPadding="false"
        android:paddingBottom="12dp" />

    <LinearLayout
        android:id="@+id/mod_dl_retry_layout"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="horizontal"
        android:paddingTop="12dp"
        android:paddingBottom="12dp"
        android:visibility="gone">

        <TextView
            android:layout_width="0dp"
            android:layout_height="match_parent"
            android:layout_marginStart="10dp"
            android:layout_weight="1"
            android:gravity="center_vertical"
            android:text="@string/modloader_dl_failed_to_load_list"
            android:textColor="#FFFF7777"
            android:textStyle="bold" />

        <Button
            android:id="@+id/forge_installer_retry_button"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="@string/global_retry" />
    </LinearLayout>

    <ProgressBar
        android:id="@+id/mod_dl_list_progress"
        style="@style/Widget.AppCompat.ProgressBar.Horizontal"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:indeterminate="true" />
</LinearLayout>
""", encoding="utf-8")


# Keep the BEXA launcher interface horizontal on phones.
manifest = root / "AndroidManifest.xml"
manifest_text = manifest.read_text(encoding="utf-8")
for activity_name in (".TestStorageActivity", ".LauncherActivity"):
    start = manifest_text.find('android:name="' + activity_name + '"')
    if start < 0:
        raise RuntimeError("Launcher activity not found: " + activity_name)
    tag_end = manifest_text.find(">", start)
    activity_tag = manifest_text[start:tag_end]
    if 'android:screenOrientation=' not in activity_tag:
        manifest_text = manifest_text[:tag_end] + ' android:screenOrientation="landscape"' + manifest_text[tag_end:]
manifest.write_text(manifest_text, encoding="utf-8")

print("BEXA dark glass launcher home UI applied.")
