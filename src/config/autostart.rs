//! "Run at startup", implemented per-OS, all per-user (no admin/root needed):
//! - Windows: `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` registry value.
//! - Linux:   `~/.config/autostart/echoflow.desktop` (XDG autostart).
//! - macOS:   `~/Library/LaunchAgents/com.echoflow.app.plist` (LaunchAgent).

#[cfg(any(windows, target_os = "linux"))]
const APP_NAME: &str = "Echoflow";

/// Makes the OS autostart entry match the desired state, pointing at the current exe.
pub fn reconcile(enabled: bool) {
    let result = if enabled { enable() } else { disable() };
    if let Err(err) = result {
        tracing::warn!("autostart reconcile failed: {err}");
    }
}

#[allow(dead_code)]
fn current_exe() -> std::io::Result<std::path::PathBuf> {
    std::env::current_exe()
}

// ---------------------------------------------------------------------------
// Windows
// ---------------------------------------------------------------------------
#[cfg(windows)]
fn enable() -> std::io::Result<()> {
    use winreg::RegKey;
    use winreg::enums::HKEY_CURRENT_USER;
    // `--hidden`: login start stays tray-only; opening the app shows it.
    let command = format!("\"{}\" --hidden", current_exe()?.display());
    let hkcu = RegKey::predef(HKEY_CURRENT_USER);
    let (run, _) = hkcu.create_subkey(r"Software\Microsoft\Windows\CurrentVersion\Run")?;
    run.set_value(APP_NAME, &command)
}

#[cfg(windows)]
fn disable() -> std::io::Result<()> {
    use winreg::RegKey;
    use winreg::enums::{HKEY_CURRENT_USER, KEY_SET_VALUE};
    let hkcu = RegKey::predef(HKEY_CURRENT_USER);
    if let Ok(run) = hkcu.open_subkey_with_flags(
        r"Software\Microsoft\Windows\CurrentVersion\Run",
        KEY_SET_VALUE,
    ) {
        match run.delete_value(APP_NAME) {
            Ok(()) => {}
            Err(err) if err.kind() == std::io::ErrorKind::NotFound => {}
            Err(err) => return Err(err),
        }
    }
    Ok(())
}

// ---------------------------------------------------------------------------
// Linux (XDG autostart .desktop)
// ---------------------------------------------------------------------------
#[cfg(target_os = "linux")]
fn autostart_path() -> std::io::Result<std::path::PathBuf> {
    let dir = dirs::config_dir()
        .ok_or_else(|| std::io::Error::other("no config dir"))?
        .join("autostart");
    std::fs::create_dir_all(&dir)?;
    Ok(dir.join("echoflow.desktop"))
}

#[cfg(target_os = "linux")]
fn enable() -> std::io::Result<()> {
    let exe = current_exe()?;
    // `--hidden`: login start stays background-only; interactive menu launches
    // (no flag) show the window — required when no system tray is available.
    let contents = format!(
        "[Desktop Entry]\nType=Application\nName={APP_NAME}\nExec=\"{}\" --hidden\nX-GNOME-Autostart-enabled=true\nTerminal=false\n",
        exe.display()
    );
    std::fs::write(autostart_path()?, contents)
}

#[cfg(target_os = "linux")]
fn disable() -> std::io::Result<()> {
    remove_if_exists(autostart_path()?)
}

// ---------------------------------------------------------------------------
// macOS (LaunchAgent plist)
// ---------------------------------------------------------------------------
#[cfg(target_os = "macos")]
fn autostart_path() -> std::io::Result<std::path::PathBuf> {
    let dir = dirs::home_dir()
        .ok_or_else(|| std::io::Error::other("no home dir"))?
        .join("Library")
        .join("LaunchAgents");
    std::fs::create_dir_all(&dir)?;
    Ok(dir.join("com.echoflow.app.plist"))
}

#[cfg(target_os = "macos")]
fn enable() -> std::io::Result<()> {
    let exe = current_exe()?;
    // Launch the bundle through LaunchServices: exec'ing the inner binary
    // directly gets it killed by TCC on first Bluetooth access.
    let app = exe
        .ancestors()
        .nth(3)
        .filter(|p| p.extension().is_some_and(|e| e == "app"))
        .unwrap_or(&exe);
    let path = app
        .display()
        .to_string()
        .replace('&', "&amp;")
        .replace('<', "&lt;")
        .replace('>', "&gt;");
    let contents = format!(
        "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n\
<!DOCTYPE plist PUBLIC \"-//Apple//DTD PLIST 1.0//EN\" \"http://www.apple.com/DTDs/PropertyList-1.0.dtd\">\n\
<plist version=\"1.0\">\n<dict>\n\
  <key>Label</key><string>com.echoflow.app</string>\n\
  <key>ProgramArguments</key><array><string>/usr/bin/open</string><string>{path}</string><string>--args</string><string>--hidden</string></array>\n\
  <key>RunAtLoad</key><true/>\n\
</dict>\n</plist>\n"
    );
    std::fs::write(autostart_path()?, contents)
}

#[cfg(target_os = "macos")]
fn disable() -> std::io::Result<()> {
    remove_if_exists(autostart_path()?)
}

#[cfg(any(target_os = "linux", target_os = "macos"))]
fn remove_if_exists(path: std::path::PathBuf) -> std::io::Result<()> {
    match std::fs::remove_file(path) {
        Ok(()) => Ok(()),
        Err(err) if err.kind() == std::io::ErrorKind::NotFound => Ok(()),
        Err(err) => Err(err),
    }
}

// ---------------------------------------------------------------------------
// Other platforms: no-op
// ---------------------------------------------------------------------------
#[cfg(not(any(windows, target_os = "linux", target_os = "macos")))]
fn enable() -> std::io::Result<()> {
    Ok(())
}
#[cfg(not(any(windows, target_os = "linux", target_os = "macos")))]
fn disable() -> std::io::Result<()> {
    Ok(())
}
