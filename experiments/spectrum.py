"""Nth Peak · A controlled frequency-grading experiment. Python 3.10+, no packages."""
import cmath
import math
import csv
import sys

def evaluate(rate, tone, length, padding):
    samples = [math.sin(2 * math.pi * tone * i / rate) for i in range(length)]
    size = length * padding
    def power(k):
        return abs(sum(y * cmath.exp(-2j * math.pi * k * i / size)
                       for i, y in enumerate(samples))) ** 2
    peak = max(range(1, size // 2 + 1), key=power)
    hz = peak * rate / size
    return rate, tone, length, size, peak, hz, int(peak == tone), int(abs(hz - tone) <= .01)

if __name__ == '__main__':
    rows = [evaluate(rate, tone, length, pad) for rate in (64, 128)
            for tone in (4, 8, 12) for length in (64, 128) for pad in (1, 2)]
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(('sample_rate_hz','tone_hz','samples','transform_length','peak_index',
                  'reported_hz','index_as_hz_pass','converted_hz_pass'))
    out.writerows(rows)
