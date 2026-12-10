//! Windows single-instance guard: a named auto-reset event. The first process
//! creates and polls it; a later launch finds it, signals it and exits, so
//! opening Echoflow again brings up the running copy instead of piling up
//! hidden tray processes (which also lock echoflow.exe for the installer).

use std::io;
use std::sync::OnceLock;

use windows::Win32::Foundation::{
    CloseHandle, ERROR_ALREADY_EXISTS, GetLastError, HANDLE, WAIT_OBJECT_0,
};
use windows::Win32::System::Threading::{CreateEventW, SetEvent, WaitForSingleObject};
use windows::core::w;

#[derive(Debug, Clone, Copy)]
pub enum ControlMsg {
    Toggle,
}

// HANDLE is not Send/Sync; keep the raw value.
static EVENT: OnceLock<usize> = OnceLock::new();

fn handle(raw: usize) -> HANDLE {
    HANDLE(raw as *mut _)
}

/// `Ok(false)`: another instance is running and was asked to show itself;
/// the caller must exit. `Ok(true)`: this process is the primary.
pub fn init() -> io::Result<bool> {
    let event = unsafe { CreateEventW(None, false, false, w!("Local\\EchoflowShow")) }
        .map_err(io::Error::other)?;
    if unsafe { GetLastError() } == ERROR_ALREADY_EXISTS {
        unsafe {
            let _ = SetEvent(event);
            let _ = CloseHandle(event);
        }
        return Ok(false);
    }
    let _ = EVENT.set(event.0 as usize);
    Ok(true)
}

pub fn try_recv() -> impl Iterator<Item = ControlMsg> {
    let signalled = EVENT
        .get()
        .is_some_and(|&raw| unsafe { WaitForSingleObject(handle(raw), 0) } == WAIT_OBJECT_0);
    signalled.then_some(ControlMsg::Toggle).into_iter()
}

/// Give up the guard before handing off to a new process (update restart),
/// so the new process becomes primary instead of signalling us and exiting.
pub fn release() {
    if let Some(&raw) = EVENT.get() {
        unsafe {
            let _ = CloseHandle(handle(raw));
        }
    }
}
