import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.math.BigDecimal;
import java.nio.charset.StandardCharsets;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Random;

/** Independent Java 8 regression suite. Contains no decimal conversion algorithm. */
public final class CachedPowerTest {
    private static final long SEED = 0x434143484544L;
    private static final Map<String, Case> CASES = new LinkedHashMap<String, Case>();
    private static final Map<String, Integer> GROUPS = new LinkedHashMap<String, Integer>();
    private static long checks, failures, mathematicalChecks, directHits, directFallbacks;
    private static final Map<String,long[]> DIRECT_GROUPS = new LinkedHashMap<String,long[]>();
    private static int reported;

    private static final class Case {
        final String group, text;
        final Long exactBits;
        final boolean invalid;
        Case(String group, String text, Long exactBits, boolean invalid) {
            this.group = group; this.text = text; this.exactBits = exactBits; this.invalid = invalid;
        }
    }
    private static void add(String group, String value) { add(group, value, null, false); }
    private static void add(String group, String value, Long bits, boolean invalid) {
        // One assertion corpus entry per lexical input; a later independently
        // known result adds its stronger expectation to an existing entry.
        Case prior = CASES.get(value);
        if (prior == null || (bits != null && prior.exactBits == null)) {
            CASES.put(value, new Case(prior == null ? group : prior.group, value, bits, invalid));
        }
    }
    private static String raw(long bits) { return "D:" + Long.toHexString(bits); }
    private static String raw(double value) { return raw(Double.doubleToRawLongBits(value)); }
    private static String escaped(String s) {
        if (s.length() > 150) return s.substring(0, 100) + "...(length=" + s.length() + ")..." + s.substring(s.length() - 30);
        return s;
    }
    private static void equal(String expected, String actual, Case c, String shape) {
        checks++;
        if (!expected.equals(actual)) {
            failures++;
            if (reported++ < 25) System.err.println("FAIL group=" + c.group + " shape=" + shape
                    + " input=" + escaped(c.text) + " expected=" + expected + " actual=" + actual);
        }
    }
    private static String call(Method method, Object... args) throws Exception {
        try { return raw((Double) method.invoke(null, args)); }
        catch (InvocationTargetException e) { return "ERR:" + e.getCause().getClass().getName(); }
    }
    private static Method[] facade(String className) throws Exception {
        Class<?> c = Class.forName(className);
        return new Method[] {
                c.getMethod("parseDouble", CharSequence.class), c.getMethod("parseDouble", char[].class),
                c.getMethod("parseDouble", byte[].class), c.getMethod("parseDouble", CharSequence.class, int.class, int.class),
                c.getMethod("parseDouble", char[].class, int.class, int.class), c.getMethod("parseDouble", byte[].class, int.class, int.class)
        };
    }
    private static String jdk(String text) {
        try { return raw(Double.parseDouble(text)); }
        catch (NumberFormatException e) { return "ERR:" + e.getClass().getName(); }
    }
    private static String expected(Case c) {
        if (c.invalid) return "ERR:java.lang.NumberFormatException";
        // Exact arithmetic constructions provide explicit expected encodings for
        // midpoint, overflow and enormous exponent inputs. Other finite decimal
        // values use an exact BigDecimal as a third, independent API oracle.
        if (c.exactBits != null) return raw(c.exactBits.longValue());
        BigDecimal exact = new BigDecimal(c.text);
        double d = exact.doubleValue();
        if (exact.signum() == 0 && c.text.charAt(0) == '-') d = -0.0d;
        mathematicalChecks++;
        return raw(d);
    }
    private static void check(Case c, Method[] oracle, Method[] candidate, Method direct) throws Exception {
        String expected = expected(c);
        equal(expected, jdk(c.text), c, "JDK oracle");
        equal(expected, call(oracle[0], c.text), c, "shaded original oracle");
        equal(expected, call(candidate[0], c.text), c, "String whole");
        equal(expected, call(candidate[0], new StringBuilder(c.text)), c, "StringBuilder whole");
        equal(expected, call(candidate[1], c.text.toCharArray()), c, "char[] whole");
        equal(expected, call(candidate[2], c.text.getBytes(StandardCharsets.US_ASCII)), c, "byte[] whole");
        String padded = "[invalid-prefix:" + c.text + ":invalid-suffix]";
        int offset = "[invalid-prefix:".length(), length = c.text.length();
        equal(expected, call(candidate[3], padded, offset, length), c, "String slice");
        equal(expected, call(candidate[3], new StringBuilder(padded), offset, length), c, "StringBuilder slice");
        equal(expected, call(candidate[4], padded.toCharArray(), offset, length), c, "char[] slice");
        equal(expected, call(candidate[5], padded.getBytes(StandardCharsets.US_ASCII), offset, length), c, "byte[] slice");
        if (direct != null) {
            try {
                double d = (Double) direct.invoke(null, c.text, 0, c.text.length());
                long[] coverage = DIRECT_GROUPS.get(c.group);
                if (coverage == null) { coverage = new long[2]; DIRECT_GROUPS.put(c.group, coverage); }
                if (Double.isNaN(d)) { directFallbacks++; coverage[1]++; }
                else { directHits++; coverage[0]++; equal(expected, raw(d), c, "direct converter handled"); }
            } catch (InvocationTargetException e) {
                // A tryParse-style converter may fall back using NaN, but may not
                // leak malformed-input exceptions through its private fast path.
                equal("NaN sentinel or correct value", "ERR:" + e.getCause().getClass().getName(), c, "direct converter");
            }
        }
    }
    private static String repeat(char c, int length) {
        StringBuilder s = new StringBuilder(length);
        for (int i = 0; i < length; i++) s.append(c);
        return s.toString();
    }
    private static void signed(String group, String text) { add(group, text); add(group, "-" + text); }
    private static void knownSigned(String group, String text, long positiveBits) {
        add(group, text, positiveBits, false);
        add(group, "-" + text, positiveBits | Long.MIN_VALUE, false);
    }
    private static void build() {
        String[] edges = {
            "1", "999999999999999999", "1000000000000000000", "1000000000000000001",
            "9223372036854775806", "9223372036854775807", "9223372036854775808", "9223372036854775809",
            "9999999999999999998", "9999999999999999999", "10000000000000000000",
            "18446744073709551614", "18446744073709551615", "18446744073709551616", "18446744073709551617"
        };
        for (int q = -400; q <= 400; q++) for (String n : edges) signed("power-and-uint64-sweep", n + "e" + q);

        // Long exact integers whose initial nineteen digits form a rounding
        // interval; discarded zeros, nonzero sticky tails and all-nines tails.
        String[] prefixes = {"1000000000000000000", "3141592653589793238", "9223372036854775807",
                "9223372036854775808", "9999999999999999999"};
        for (String prefix : prefixes) for (int extra : new int[]{1,2,7,31,100,1000}) {
            for (String tail : new String[]{repeat('0',extra), repeat('9',extra), repeat('0',extra - 1) + "1"}) {
                for (int q : new int[]{-343,-324,-309,-40,0,40,288,308}) {
                    signed("long-significand-intervals", prefix + tail + "e" + (q - extra));
                }
            }
        }

        // Decimal point placement and exponent accounting across 19/20/21 digits.
        for (String n : new String[]{"1000000000000000001", "9999999999999999999", "18446744073709551615", "184467440737095516151"}) {
            for (int p : new int[]{0,1,7,17,18,n.length()-1,n.length()}) {
                if (p > n.length()) continue;
                for (int q : new int[]{-350,-327,-310,-20,0,20,290,310}) {
                    signed("long-decimal-point", n.substring(0,p) + "." + n.substring(p) + "e" + q);
                }
            }
        }

        // Exact midpoints between adjacent IEEE encodings, plus perturbations
        // extending hundreds/thousands of decimal places below their last digit.
        long[] anchors = {0L, 1L, 2L, 0x000ffffffffffffeL, 0x000fffffffffffffL, 0x0010000000000000L,
                0x0010000000000001L, 0x3e70000000000000L, 0x3fefffffffffffffL, 0x3ff0000000000000L,
                0x3ff0000000000001L, 0x400921fb54442d17L, 0x433fffffffffffffL, 0x4340000000000000L,
                0x7feffffffffffffdL, 0x7feffffffffffffeL};
        for (long bits : anchors) {
            BigDecimal low = new BigDecimal(Double.longBitsToDouble(bits));
            BigDecimal high = new BigDecimal(Double.longBitsToDouble(bits + 1));
            BigDecimal mid = low.add(high).divide(BigDecimal.valueOf(2));
            long tie = (bits & 1L) == 0 ? bits : bits + 1;
            for (int places : new int[]{80,400,1200}) {
                BigDecimal epsilon = BigDecimal.ONE.scaleByPowerOfTen(-mid.scale() - places);
                knownSigned("deep-halfway", mid.subtract(epsilon).toPlainString(), bits);
                knownSigned("deep-halfway", mid.toPlainString(), tie);
                knownSigned("deep-halfway", mid.add(epsilon).toPlainString(), bits + 1);
            }
        }
        // Overflow midpoint is max-finite + half of its binade's final ulp.
        BigDecimal overflow = new BigDecimal(Double.MAX_VALUE).add(new BigDecimal(2).pow(970));
        for (int places : new int[]{3,400,1200}) {
            BigDecimal epsilon = BigDecimal.ONE.scaleByPowerOfTen(-places);
            knownSigned("overflow-halfway", overflow.subtract(epsilon).toPlainString(), 0x7fefffffffffffffL);
            knownSigned("overflow-halfway", overflow.toPlainString(), 0x7ff0000000000000L);
            knownSigned("overflow-halfway", overflow.add(epsilon).toPlainString(), 0x7ff0000000000000L);
        }

        Random r = new Random(SEED);
        for (int digits : new int[]{19,20,21,32,64,100,1000}) for (int j = 0; j < 140; j++) {
            StringBuilder n = new StringBuilder(digits);
            n.append((char)('1' + r.nextInt(9)));
            for (int i = 1; i < digits; i++) n.append((char)('0' + r.nextInt(10)));
            int q = r.nextInt(801) - 400 - (digits - 19);
            signed("random-long-decimal", n.toString() + "e" + q);
        }

        // Exponent parsing: saturation, zeros before the first significant
        // exponent digit, exponent/int overflow and zero sign preservation.
        for (int zeros : new int[]{1,9,30,300,1500}) for (int q : new int[]{0,22,308,324,400}) {
            for (String n : new String[]{"0", "1", "18446744073709551615"}) {
                signed("leading-zero-exponents", n + "e+" + repeat('0',zeros) + q);
                signed("leading-zero-exponents", n + "e-" + repeat('0',zeros) + q);
            }
        }
        for (String exponent : new String[]{"2147483647","2147483648","4294967296",repeat('9',1500)}) {
            for (String n : new String[]{"0", "1", "18446744073709551615"}) {
                for (String sign : new String[]{"+","-"}) {
                    long expected = n.equals("0") || sign.equals("-") ? 0L : 0x7ff0000000000000L;
                    knownSigned("saturated-exponents", n + "e" + sign + exponent, expected);
                }
            }
        }
        for (String n : new String[]{"18446744073709551615", repeat('9',100), repeat('0',1000)}) {
            for (String tail : new String[]{"e", "e+", "e-", "e400x", "e-400x", "e+2147483648x", "e" + repeat('9',1500) + "x", ".1.2", "e1e2"}) {
                add("malformed-long", n + tail, null, true);
                add("malformed-long", "-" + n + tail, null, true);
            }
        }
    }
    private static String groupsJson() {
        StringBuilder out = new StringBuilder("{");
        for (Map.Entry<String,Integer> e : GROUPS.entrySet()) {
            if (out.length() > 1) out.append(',');
            out.append('"').append(e.getKey()).append("\":").append(e.getValue());
        }
        return out.append('}').toString();
    }
    private static String directGroupsJson() {
        StringBuilder out = new StringBuilder("{");
        for (Map.Entry<String,long[]> e : DIRECT_GROUPS.entrySet()) {
            if (out.length() > 1) out.append(',');
            out.append('"').append(e.getKey()).append("\":{\"handled\":")
                    .append(e.getValue()[0]).append(",\"fallback\":").append(e.getValue()[1]).append('}');
        }
        return out.append('}').toString();
    }
    public static void main(String[] args) throws Exception {
        String className = args.length == 0 ? "org.kimble365.reader.re.numbers.DoubleParserRE" : args[0];
        Method[] candidate = facade(className);
        Method[] oracle = facade("com.fasterxml.jackson.core.io.doubleparser.JavaDoubleParser");
        Method direct = null;
        if (args.length > 1) {
            direct = Class.forName(args[1]).getDeclaredMethod(args.length > 2 ? args[2] : "tryParse", Object.class,int.class,int.class);
            direct.setAccessible(true);
        }
        build();
        long start = System.nanoTime();
        for (Case c : CASES.values()) {
            Integer count = GROUPS.get(c.group);
            GROUPS.put(c.group, count == null ? 1 : count + 1);
            check(c, oracle, candidate, direct);
        }
        double seconds = (System.nanoTime() - start) / 1e9;
        System.out.println("{\"cases\":" + CASES.size() + ",\"checks\":" + checks + ",\"failures\":" + failures
                + ",\"big_decimal_oracle_cases\":" + mathematicalChecks + ",\"seed\":" + SEED
                + ",\"direct_hits\":" + directHits + ",\"direct_fallbacks\":" + directFallbacks
                + ",\"elapsed_seconds\":" + seconds + ",\"groups\":" + groupsJson()
                + ",\"direct_groups\":" + directGroupsJson() + "}");
        if (failures != 0) throw new AssertionError("Cached power failures=" + failures);
        if (direct != null && (directHits == 0 || directFallbacks == 0)) throw new AssertionError("Direct converter must exercise both handled and fallback cases");
        if (args.length > 3 && args[3].equals("require-long-hits")) {
            if (direct == null) throw new AssertionError("A direct scanner hook is required");
            if (DIRECT_GROUPS.get("long-significand-intervals")[0] == 0
                    || DIRECT_GROUPS.get("random-long-decimal")[0] == 0
                    || DIRECT_GROUPS.get("deep-halfway")[1] == 0) {
                throw new AssertionError("Expected handled long intervals/random decimals and ambiguous halfway fallbacks");
            }
        }
    }
}
