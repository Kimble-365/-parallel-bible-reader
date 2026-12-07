package org.kimble365.reader.re.numbers;

/**
 * Independently written exact-range decimal path. No approximate conversion:
 * an exactly representable integer and an exactly representable power of ten
 * undergo ONE IEEE-754 operation. All other cases defer to the established parser.
 */
strictfp final class DoubleFast {
    private static final long MAX_EXACT = 9007199254740992L;
    private static final double[] POW10 = {
        1d, 10d, 100d, 1000d, 10000d, 100000d, 1000000d, 10000000d,
        100000000d, 1000000000d, 10000000000d, 100000000000d,
        1000000000000d, 10000000000000d, 100000000000000d,
        1000000000000000d, 10000000000000000d, 100000000000000000d,
        1000000000000000000d, 10000000000000000000d,
        100000000000000000000d, 1000000000000000000000d,
        10000000000000000000000d
    };
    private DoubleFast() {}
    // NaN means "not handled", never a parsed NaN value.
    static double tryParse(Object value, int offset, int length) {
        if (length == 0 || length > 18) return Double.NaN;
        int end = offset + length, i = offset;
        boolean negative = false;
        char c = Inputs.at(value, i);
        if (c == '-' || c == '+') { negative = c == '-'; if (++i == end) return Double.NaN; }
        long n = 0;
        int digits = 0, fractional = 0;
        boolean dot = false;
        while (i < end) {
            c = Inputs.at(value, i);
            if (c >= '0' && c <= '9') {
                // 16 digits fit long, then explicitly require exact double range.
                if (++digits > 16) return Double.NaN;
                n = n * 10 + c - '0';
                if (dot) fractional++;
                i++;
            } else if (c == '.' && !dot) { dot = true; i++; }
            else break;
        }
        if (digits == 0 || n > MAX_EXACT) return Double.NaN;
        int exponent = 0;
        if (i < end && (Inputs.at(value, i) == 'e' || Inputs.at(value, i) == 'E')) {
            i++;
            if (i == end) return Double.NaN;
            boolean minus = false;
            c = Inputs.at(value, i);
            if (c == '+' || c == '-') { minus = c == '-'; i++; }
            int start = i;
            while (i < end) {
                c = Inputs.at(value, i++);
                if (c < '0' || c > '9') return Double.NaN;
                // Saturate safely; nonzero numbers with this exponent fall back.
                if (exponent < 1000) exponent = exponent * 10 + c - '0';
            }
            if (i == start) return Double.NaN;
            if (minus) exponent = -exponent;
        }
        if (i != end) return Double.NaN;
        if (n == 0) return negative ? -0.0d : 0.0d;
        exponent -= fractional;
        if (exponent < -22 || exponent > 22) return Double.NaN;
        double result = (double)n;
        if (exponent < 0) result /= POW10[-exponent];
        else if (exponent > 0) result *= POW10[exponent];
        return negative ? -result : result;
    }
}
