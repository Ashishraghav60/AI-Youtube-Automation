from moviepy import (
    CompositeVideoClip,
    concatenate_videoclips,
    vfx,
)



# ==================================================
# Fade Transition
# ==================================================

def fade_transition(
    clip1,
    clip2,
    duration=0.5
):
    """
    Creates a smooth fade between two clips.
    """


    clip1 = clip1.with_effects(
        [
            vfx.FadeOut(duration)
        ]
    )


    clip2 = clip2.with_effects(
        [
            vfx.FadeIn(duration)
        ]
    )


    return [
        clip1,
        clip2
    ]



# ==================================================
# Cross Dissolve
# ==================================================

def cross_dissolve(
    clip1,
    clip2,
    duration=0.5
):
    """
    Creates a cross dissolve transition.
    """


    clip2 = (
        clip2
        .with_start(
            clip1.duration - duration
        )
        .with_effects(
            [
                vfx.FadeIn(duration)
            ]
        )
    )


    final = CompositeVideoClip(
        [
            clip1,
            clip2,
        ]
    )


    return final



# ==================================================
# Apply Transition Between Clips
# ==================================================

def apply_transition(
    clips,
    transition="fade"
):
    """
    Applies transitions to a list of clips.
    """


    if len(clips) <= 1:

        return clips



    result = []


    for index, clip in enumerate(clips):

        result.append(
            clip
        )


        if index < len(clips) - 1:

            next_clip = clips[index + 1]


            if transition == "fade":

                transitioned = fade_transition(
                    clip,
                    next_clip
                )


                result.extend(
                    transitioned[1:]
                )


            elif transition == "cross":

                result.append(
                    cross_dissolve(
                        clip,
                        next_clip
                    )
                )



    return result



# ==================================================
# Concatenate With Transition
# ==================================================

def combine_with_transitions(
    clips,
    transition="fade"
):
    """
    Final helper used by video.py.
    """


    processed = apply_transition(
        clips,
        transition
    )


    return concatenate_videoclips(
        processed,
        method="compose"
    )