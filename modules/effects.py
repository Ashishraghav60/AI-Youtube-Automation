import random

from moviepy import (
    vfx,
)


# ==================================================
# Apply Zoom Effect
# ==================================================

def zoom_effect(clip, zoom_factor=1.08):
    """
    Creates a slow zoom-in effect.
    """

    def resize(get_frame, t):

        frame = get_frame(t)

        return frame


    return clip.resized(
        lambda t: 1 + (
            (zoom_factor - 1)
            *
            t
            /
            clip.duration
        )
    )



# ==================================================
# Apply Fade Effects
# ==================================================

def fade_effect(clip, duration=0.5):

    clip = clip.with_effects(
        [
            vfx.FadeIn(duration),
            vfx.FadeOut(duration),
        ]
    )

    return clip



# ==================================================
# Cinematic Enhancement
# ==================================================

def cinematic_effect(clip):

    """
    Applies small visual improvements
    for Shorts style.
    """

    clip = clip.with_effects(
        [
            vfx.LumContrast(
                lum=5,
                contrast=1.1,
            )
        ]
    )

    return clip



# ==================================================
# Random Effect Selector
# ==================================================

def apply_random_effect(clip):

    """
    Gives each clip a slightly different style.
    """

    effects = [
        zoom_effect,
        fade_effect,
        cinematic_effect,
    ]


    selected = random.choice(
        effects
    )


    print(
        f"✨ Applying effect: {selected.__name__}"
    )


    return selected(
        clip
    )