//! Color tokens — Echoflow palette: deep navy surfaces, blue→cyan accent
//! (the app icon's gradient). Surfaces are white overlays on the baked base.

use gpui::{Hsla, rgb, rgba};

/// Body / primary text
pub fn foreground() -> Hsla {
    rgb(0xf2f5fb).into()
}

/// Secondary text
pub fn muted() -> Hsla {
    rgb(0x93a0b8).into()
}

/// Muted text at 60% (footer / progress labels)
pub fn muted_dim() -> Hsla {
    rgba(0x93a0b899).into()
}

/// Accent — blue (solid fills, toggles, active states)
pub fn brand() -> Hsla {
    rgb(0x3d7bff).into()
}

/// Accent gradient end — cyan
pub fn brand_end() -> Hsla {
    rgb(0x2bc8ff).into()
}

/// Secondary accent / battery label — light blue
pub fn brand_secondary() -> Hsla {
    rgb(0x8fc2ff).into()
}

/// Text on brand fills
pub fn brand_foreground() -> Hsla {
    rgb(0xffffff).into()
}

/// Brand at 10% — icon tile backgrounds
pub fn brand_10() -> Hsla {
    rgba(0x3d7bff1a).into()
}

/// Brand at 15% — header tile
pub fn brand_15() -> Hsla {
    rgba(0x3d7bff26).into()
}

/// Brand at 40% — header tile ring
pub fn brand_40() -> Hsla {
    rgba(0x3d7bff66).into()
}

/// Brand at 20% — hover on update pill
pub fn brand_20() -> Hsla {
    rgba(0x3d7bff33).into()
}

/// Success / connected — mint
pub fn success() -> Hsla {
    rgb(0x3ddc97).into()
}

pub fn success_25() -> Hsla {
    rgba(0x3ddc9740).into()
}

pub fn success_14() -> Hsla {
    rgba(0x3ddc9724).into()
}

pub fn success_40() -> Hsla {
    rgba(0x3ddc9766).into()
}

pub fn success_text() -> Hsla {
    rgb(0x7ef0bf).into()
}

/// Error / disconnected
pub fn error() -> Hsla {
    rgb(0xff6b6b).into()
}

pub fn error_25() -> Hsla {
    rgba(0xff6b6b40).into()
}

pub fn error_14() -> Hsla {
    rgba(0xff6b6b24).into()
}

pub fn error_40() -> Hsla {
    rgba(0xff6b6b66).into()
}

pub fn error_text() -> Hsla {
    rgb(0xff9a9a).into()
}

/// Error copy (update failure)
pub fn error_copy() -> Hsla {
    rgb(0xe85d5d).into()
}

/// Amber battery mid
pub fn warning() -> Hsla {
    rgb(0xffb547).into()
}

/// Surface — white 5% (cards on graphite)
pub fn surface() -> Hsla {
    rgba(0xffffff0d).into()
}

/// Surface elevated — white 9%
pub fn surface_elevated() -> Hsla {
    rgba(0xffffff17).into()
}

/// Border subtle — white 7%
pub fn border_subtle() -> Hsla {
    rgba(0xffffff12).into()
}

/// Border medium — white 10% (header rule)
pub fn border_medium() -> Hsla {
    rgba(0xffffff1a).into()
}

/// Border strong — white 18%
pub fn border_strong() -> Hsla {
    rgba(0xffffff2e).into()
}

/// Toggle / progress track off — white 12%
pub fn toggle_off() -> Hsla {
    rgba(0xffffff1f).into()
}

/// Toggle thumb
pub fn toggle_thumb() -> Hsla {
    rgb(0xffffff).into()
}

/// Hover subtle — white 6%
pub fn hover_subtle() -> Hsla {
    rgba(0xffffff0f).into()
}

/// Hover medium — white 10%
pub fn hover_medium() -> Hsla {
    rgba(0xffffff1a).into()
}

/// Track behind segmented controls — white 5%
pub fn overlay_bg() -> Hsla {
    rgba(0xffffff0d).into()
}

/// Dialog / popover fill
pub fn popup_bg() -> Hsla {
    rgba(0x141a2af2).into()
}

/// Spinner / accent strokes that should read as brand
pub fn spinner() -> Hsla {
    brand()
}

/// Blue → cyan fill for selected/primary elements (the icon gradient).
pub fn accent_gradient() -> gpui::Background {
    gpui::linear_gradient(
        135.,
        gpui::linear_color_stop(rgb(0x2f6bff), 0.),
        gpui::linear_color_stop(rgb(0x2bc8ff), 1.),
    )
}
