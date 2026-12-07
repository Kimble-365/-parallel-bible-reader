"""Generate/prove normalized64-bit power-of-ten intervals using exact integers only."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'src/main/java/org/kimble365/reader/re/numbers/CachedPowers.java'
LOW, HIGH = -342, 308

def generate():
    powers, shifts, exact = [], [], []
    for q in range(LOW, HIGH + 1):
        a, b = (10 ** q, 1) if q >= 0 else (1, 10 ** -q)
        e = a.bit_length() - b.bit_length()
        below = a < (b << e) if e >= 0 else (a << -e) < b
        if below:
            e -= 1
        shift = e - 63
        numerator, denominator = (a, b << shift) if shift >= 0 else (a << -shift, b)
        t, remainder = divmod(numerator, denominator)
        if not 1 << 63 <= t < 1 << 64: raise ValueError('Cached mantissa is not normalized at q='+str(q))
        if not t * denominator <= numerator < (t + 1) * denominator: raise ValueError('Cached interval does not enclose the exact power at q='+str(q))
        if (remainder == 0) != (0 <= q <= 27): raise ValueError('Cached exact flag mismatch at q='+str(q))
        powers.append(t); shifts.append(shift); exact.append(remainder == 0)
    lines = [
        'package org.kimble365.reader.re.numbers;', '',
        '/** Generated mathematical intervals; run tools/generate_cached_powers.py --check.',
        ' * For each q: T*2^E <= 10^q < (T+1)*2^E. Exact for q=0..27.',
        ' * Constants are calculated from integer powers, not copied from upstream code. */',
        'final class CachedPowers {', '    static final int MIN = -342, MAX = 308;',
        '    private CachedPowers() {}', '    static final long[] MANTISSA = {'
    ]
    for i in range(0, len(powers), 4):
        lines.append('        '+', '.join('0x%016xL' % n for n in powers[i:i+4])+',')
    lines += ['    };', '    static final short[] SHIFT = {']
    for i in range(0, len(shifts), 12):
        lines.append('        '+', '.join(map(str, shifts[i:i+12]))+',')
    lines += ['    };', '}', '']
    data = '\n'.join(lines).encode()
    proof = {'entries':len(powers),'q_range':[LOW,HIGH],'width_bits':64,
             'exact_exponents':[0,27],'arithmetic':'Python exact integers; floor, remainder and enclosure asserted for every entry',
             'java_source_sha256':hashlib.sha256(data).hexdigest()}
    return data, proof

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    data, proof = generate()
    if args.check:
        if TARGET.read_bytes() != data: raise ValueError('Cached-power source differs from exact generated values')
    else:
        TARGET.parent.mkdir(parents=True,exist_ok=True);TARGET.write_bytes(data)
        (ROOT/'spec/cached-power-generation.json').write_text(json.dumps(proof,indent=2)+'\n')
    print(json.dumps(proof))

if __name__ == '__main__':main()
