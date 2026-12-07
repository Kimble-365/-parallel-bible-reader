package org.kimble365.reader.re.numbers;

/**
 * Decimal scanner with exact-operand and certified cached-power paths.
 * Unsupported syntax and uncertified rounding intervals use the established parser.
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
        if (length <= 18) {
            double small = trySmall(value, offset, length);
            if (small == small) return small;
        }
        return tryWide(value, offset, length);
    }
    private static double trySmall(Object value, int offset, int length) {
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
    /** Read arbitrarily long decimal literals without constructing a temporary String. */
    private static double tryWide(Object value, int offset, int length) {
        int i = offset, end = offset + length;
        while (i < end && Inputs.at(value, i) <= ' ') i++;
        while (i < end && Inputs.at(value, end - 1) <= ' ') end--;
        if (i == end) return Double.NaN;
        boolean negative = false;
        char c = Inputs.at(value, i);
        if (c == '-' || c == '+') { negative = c == '-'; if (++i == end) return Double.NaN; }
        long n = 0;
        int kept = 0, fractional = 0, dropped = 0;
        boolean point = false, any = false, nonzeroTail = false, bulk = true;
        while (i < end) {
            if (kept == 19 && bulk && end - i >= 8) {
                int batch = eightDigits(value, i);
                if (batch >= 0) {
                    dropped += 8;
                    if (point) fractional += 8;
                    nonzeroTail |= batch != 0;
                    i += 8;
                    continue;
                }
                bulk = false;
            }
            c = Inputs.at(value, i);
            if (c >= '0' && c <= '9') {
                any = true;
                int digit = c - '0';
                if (point) fractional++;
                if (kept < 19) {
                    // Leading zeroes do not consume the significant-digit budget.
                    if (kept != 0 || digit != 0) { n = n * 10 + digit; kept++; }
                } else { dropped++; nonzeroTail |= digit != 0; }
                i++;
            } else if (c == '.' && !point) { point = true; bulk = true; i++; }
            else break;
        }
        if (!any) return Double.NaN;
        long exponent = 0;
        if (i < end && ((Inputs.at(value, i) | 32) == 'e')) {
            i++;
            if (i == end) return Double.NaN;
            boolean minus = false;
            c = Inputs.at(value, i);
            if (c == '+' || c == '-') { minus = c == '-'; i++; }
            int start = i;
            while (i < end) {
                c = Inputs.at(value, i);
                if (c < '0' || c > '9') break;
                // Cap far beyond any possible cancellation by int-sized input counts.
                if (exponent < (1L << 40)) exponent = exponent * 10 + c - '0';
                i++;
            }
            if (i == start) return Double.NaN;
            if (minus) exponent = -exponent;
        }
        if (i < end) {
            c = Inputs.at(value, i);
            if (c == 'f' || c == 'F' || c == 'd' || c == 'D') i++;
        }
        if (i != end) return Double.NaN;
        if (n == 0) return negative ? -0.0 : 0.0;
        long q = exponent - fractional + dropped;
        double result;
        if (q < CachedPowers.MIN) result = 0.0;
        else if (q > CachedPowers.MAX) result = Double.POSITIVE_INFINITY;
        else {
            result = DecimalBinary.tryConvert(n, (int)q);
            if (result != result) return Double.NaN;
            if (nonzeroTail) {
                double upper = DecimalBinary.tryConvert(n + 1, (int)q);
                if (upper != result) return Double.NaN;
            }
        }
        return negative ? -result : result;
    }

    /** Validate eight ASCII digits together; return zero/nonzero tail information. */
    private static int eightDigits(Object value, int i) {
        int a = Inputs.at(value, i) - '0', b = Inputs.at(value, i + 1) - '0';
        int c = Inputs.at(value, i + 2) - '0', d = Inputs.at(value, i + 3) - '0';
        int e = Inputs.at(value, i + 4) - '0', f = Inputs.at(value, i + 5) - '0';
        int g = Inputs.at(value, i + 6) - '0', h = Inputs.at(value, i + 7) - '0';
        int invalid = a | (9-a) | b | (9-b) | c | (9-c) | d | (9-d)
                    | e | (9-e) | f | (9-f) | g | (9-g) | h | (9-h);
        return invalid < 0 ? -1 : a | b | c | d | e | f | g | h;
    }

}
