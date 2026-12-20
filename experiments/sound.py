from math import floor
from struct import Struct
from wave import open

frame_rate = 11025


def encode(x):
    """Encode float x between -1 and 1 as two bytes (short int)
    (See https://docs.python.org/3/library/struct.html#format-characters)
    """
    i = int(16384 * x)
    return Struct("h").pack(i)


def play(sampler, name="sound.wav", seconds=2):
    """Write the output of a sampler function as a wav file.
    (See https://docs.python.org/3/library/wave.html#wave.open)
    """

    out = open(name, "wb")
    out.setnchannels(1)
    out.setsampwidth(2)
    out.setframerate(frame_rate)

    t = 0
    while t < seconds * frame_rate:
        sample = sampler(t)
        out.writeframes(encode(sample))
        t += 1
    out.close()


def tri(freq, ampl=0.3):
    """A continuous trianlge wave"""
    period = frame_rate // freq

    def sampler(t):
        saw_wave = t / period - floor(t / period + 0.5)
        tri_wave = 2 * abs(2 * saw_wave) - 1
        return ampl * tri_wave

    return sampler


c_freq, e_freq, g_freq = 261.63, 329.63, 392.00


def both(f, g):
    return lambda t: f(t) + g(t)


def note(f, start, end, fade=0.01):
    def sampler(t):
        seconds = t / frame_rate
        if seconds < start:
            return 0
        elif seconds > end:
            return 0
        elif seconds < start + fade:
            return (seconds - start) / fade * f(t)
        elif seconds > end - fade:
            return (end - seconds) / fade * f(t)
        else:
            return f(t)

    return sampler


c, e = tri(c_freq), tri(e_freq)

play(both(note(c, 0, 1 / 4), note(e, 1 / 2, 1)))
