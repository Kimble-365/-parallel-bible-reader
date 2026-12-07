package org.kimble365.reader.re.numbers;

/** Certified cached-power conversion. All significand/limb arithmetic is unsigned. */
final class DecimalBinary {
    private static final long INFINITY = 0x7ff0000000000000L;
    private DecimalBinary() {}

    // NaN means the enclosing interval straddles a rounding boundary.
    static double tryConvert(long n, int q) {
        if (n == 0) return 0.0;
        // Even UINT64_MAX * 10^-343 is below half the smallest subnormal.
        if (q < CachedPowers.MIN) return 0.0;
        if (q > CachedPowers.MAX) return Double.POSITIVE_INFINITY;
        int index = q - CachedPowers.MIN;
        long t = CachedPowers.MANTISSA[index];
        int scale = CachedPowers.SHIFT[index];
        long lo = n * t, hi = unsignedMultiplyHigh(n, t);
        long lower = roundedBits(hi, lo, scale);
        if (q >= 0 && q <= 27) return Double.longBitsToDouble(lower);
        long upperLo = lo + n;
        long upperHi = hi + (Long.compareUnsigned(upperLo, lo) < 0 ? 1 : 0);
        long upper = roundedBits(upperHi, upperLo, scale);
        return lower == upper ? Double.longBitsToDouble(lower) : Double.NaN;
    }

    /** High half of an unsigned64-by64 product, using only Java8 primitives. */
    static long unsignedMultiplyHigh(long a, long b) {
        long al = a & 0xffffffffL, ah = a >>> 32;
        long bl = b & 0xffffffffL, bh = b >>> 32;
        long low = al * bl;
        long middle = ah * bl + (low >>> 32);
        long middleLow = (middle & 0xffffffffL) + al * bh;
        return ah * bh + (middle >>> 32) + (middleLow >>> 32);
    }

    /** Round the full128-bit integer times2^scale once, including subnormal precision. */
    static long roundedBits(long hi, long lo, int scale) {
        if ((hi | lo) == 0) return 0;
        int bits = hi != 0 ? 128 - Long.numberOfLeadingZeros(hi) : 64 - Long.numberOfLeadingZeros(lo);
        int exponent = scale + bits - 1;
        if (exponent > 1023) return INFINITY;
        boolean subnormal = exponent < -1022;
        int shift = subnormal ? -1074 - scale : bits - 53;
        // All generated mantissas have64 bits, so nonzero products require a right shift.
        long m;
        boolean guard, sticky;
        if (shift > 128) return 0;
        if (shift == 128) {
            m = 0; guard = hi < 0; sticky = (hi & Long.MAX_VALUE) != 0 || lo != 0;
        } else if (shift > 64) {
            int s = shift - 64;
            m = hi >>> s;
            guard = ((hi >>> (s - 1)) & 1) != 0;
            sticky = lo != 0 || (hi & ((1L << (s - 1)) - 1)) != 0;
        } else if (shift == 64) {
            m = hi; guard = lo < 0; sticky = (lo & Long.MAX_VALUE) != 0;
        } else {
            m = (hi << (64 - shift)) | (lo >>> shift);
            guard = ((lo >>> (shift - 1)) & 1) != 0;
            sticky = (lo & ((1L << (shift - 1)) - 1)) != 0;
        }
        if (guard && (sticky || (m & 1) != 0)) m++;
        // Subnormal fraction0..2^52 includes a rounded carry into the smallest normal.
        if (subnormal) return m;
        if (m == (1L << 53)) { m >>>= 1; exponent++; }
        if (exponent > 1023) return INFINITY;
        return ((long)(exponent + 1023) << 52) | (m & 0xfffffffffffffL);
    }
}
