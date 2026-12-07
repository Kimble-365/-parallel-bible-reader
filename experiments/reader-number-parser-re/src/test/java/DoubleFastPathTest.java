import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.math.BigDecimal;
import java.nio.charset.StandardCharsets;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.Map;
import java.util.Random;
import java.util.Set;

/**
 * Independent differential tests for an exact decimal double fast path.
 * No parser algorithm or source is copied from the upstream library.
 * The JDK conversion and hash-pinned shaded library are separate runtime oracles.
 * Java 8 source/API compatible.
 */
public final class DoubleFastPathTest {
    private static final long SEED = 0x434c494e474552L;
    private static final int RANDOM_CASES = 6000;
    private static long cases;
    private static long checks;
    private static int failures;
    private static int oracleDisagreements;
    private static final Map<String, Integer> groupSizes = new LinkedHashMap<>();
    private static final Map<String, Set<String>> corpus = new LinkedHashMap<>();
    private static final Map<String, Long> arithmeticExpected = new LinkedHashMap<>();

    private static void add(String group, String value) {
        Set<String> values = corpus.get(group);
        if (values == null) { values = new LinkedHashSet<>(); corpus.put(group, values); }
        values.add(value);
    }

    private static String escaped(String s) {
        StringBuilder out = new StringBuilder();
        int limit = Math.min(s.length(), 180);
        for (int i = 0; i < limit; i++) {
            char c = s.charAt(i);
            if (c >= 32 && c < 127) out.append(c);
            else out.append(String.format("\\u%04x", (int) c));
        }
        if (s.length() > limit) out.append("...(length=").append(s.length()).append(')');
        return out.toString();
    }

    private static String bits(double value) {
        return "D:" + Long.toHexString(Double.doubleToRawLongBits(value));
    }

    private static String invoke(Method method, Object... args) throws Exception {
        try { return bits((Double) method.invoke(null, args)); }
        catch (InvocationTargetException e) { return "ERR:" + e.getCause().getClass().getName(); }
    }

    private static String jdk(String text) {
        try { return bits(Double.parseDouble(text)); }
        catch (NumberFormatException e) { return "ERR:" + e.getClass().getName(); }
    }

    private static void equal(String expected, String actual, String group, String surface, String text) {
        checks++;
        if (!expected.equals(actual)) {
            failures++;
            if (failures <= 24) System.err.println("FAIL group=" + group + " surface=" + surface
                    + " input=" + escaped(text) + " expected=" + expected + " actual=" + actual);
        }
    }

    private static void checkAll(String group, String text, Method[] original, Method[] successor) throws Exception {
        cases++;
        String expected = jdk(text);
        String oracle = invoke(original[0], text);
        Long exactBits = arithmeticExpected.get(text);
        if (exactBits != null) {
            String arithmetic = "D:" + Long.toHexString(exactBits.longValue());
            equal(arithmetic, expected, group, "independent halfway expectation / JDK", text);
            equal(arithmetic, oracle, group, "independent halfway expectation / shaded", text);
            equal(arithmetic, invoke(successor[0], text), group, "independent halfway expectation / successor", text);
        }
        if (!expected.equals(oracle)) {
            oracleDisagreements++;
            if (oracleDisagreements <= 10) System.err.println("ORACLE_DISAGREEMENT group=" + group
                    + " input=" + escaped(text) + " jdk=" + expected + " shaded=" + oracle);
        }
        // Both independently supplied oracles must agree with the successor.
        equal(expected, invoke(successor[0], text), group, "String whole", text);
        equal(oracle, invoke(successor[0], text), group, "shaded reference", text);
        equal(expected, invoke(successor[0], new StringBuilder(text)), group, "StringBuilder whole", text);
        equal(expected, invoke(successor[1], text.toCharArray()), group, "char[] whole", text);
        equal(expected, invoke(successor[2], text.getBytes(StandardCharsets.UTF_8)), group, "byte[] whole", text);
        String padded = "not-a-number[" + text + "]not-a-number";
        int offset = "not-a-number[".length();
        byte[] bytes = padded.getBytes(StandardCharsets.UTF_8);
        int byteLength = text.getBytes(StandardCharsets.UTF_8).length;
        equal(expected, invoke(successor[3], padded, offset, text.length()), group, "String slice", text);
        equal(expected, invoke(successor[3], new StringBuilder(padded), offset, text.length()), group, "StringBuilder slice", text);
        equal(expected, invoke(successor[4], padded.toCharArray(), offset, text.length()), group, "char[] slice", text);
        equal(expected, invoke(successor[5], bytes, offset, byteLength), group, "byte[] slice", text);
    }

    private static Method[] methods(Class<?> type) throws Exception {
        return new Method[] {
                type.getMethod("parseDouble", CharSequence.class),
                type.getMethod("parseDouble", char[].class),
                type.getMethod("parseDouble", byte[].class),
                type.getMethod("parseDouble", CharSequence.class, int.class, int.class),
                type.getMethod("parseDouble", char[].class, int.class, int.class),
                type.getMethod("parseDouble", byte[].class, int.class, int.class)
        };
    }

    private static void buildCorpus() {
        String[] literals = {"0", "-0", "+0", "0.0", "-0.0", "-0e22", "-0e-22", "-0e999999999",
                "-0e-999999999", "-0x0p0", "NaN", "+NaN", "-NaN", "Infinity", "+Infinity", "-Infinity",
                "1", "+1", "-1", ".1", "1.", "+.1", "1.25", "0.125", "123456789012345", "16777217",
                "0x1.fffffffffffffp1023", "0x1p-1074", "-0x1p-1074", "0X.8P-2f", "1f", "1d", "1F", "1D",
                "1e2147483648", "1e-2147483648", "0e2147483648", "0e-2147483648"};
        for (String s : literals) { add("syntax-and-special", s); add("syntax-and-special", " \t" + s + "\r\n"); }
        String[] invalid = {"", " ", "+", "-", ".", "+.", "--1", "+-1", "1_0", "1,0", "1 0", "1..0",
                "1e", "1e+", "1e-", "1e1e1", "1.0x", "0x1", "0x.p1", "0x1p", "0x1p+", "0x1p-", "0x1p1p1",
                "nan", "infinity", "NaNf", "Infinityd", "١", "１２", "\u00a01\u00a0", "1\u00001", "1e2147483648x",
                "1e-2147483648x", "12.0ff", "1e2dd", "1e2fX", "1\ud800", "\udfff1"};
        for (String s : invalid) add("malformed", s);
        for (int c = 0; c <= 32; c++) {
            add("ascii-trimming", ((char)c) + "-1.25" + ((char)c));
            add("ascii-trimming", "1" + ((char)c) + "2");
        }

        // The region where a Clinger n*10^q or n/10^-q fast path can be exact.
        long[] significands = {0, 1, 2, 5, 9, 10, 99, 100, 99999999999999L, 999999999999999L,
                1000000000000000L, 9007199254740990L, 9007199254740991L, 9007199254740992L,
                9007199254740993L, 9999999999999999L, Long.MAX_VALUE};
        int[] powers = {-324, -323, -309, -308, -24, -23, -22, -21, -1, 0, 1, 21, 22, 23, 24, 308, 309};
        for (long n : significands) for (int q : powers) {
            add("exactness-boundary", Long.toString(n) + "e" + q);
            add("exactness-boundary", "-" + n + "e" + q);
            add("exactness-boundary", "00000" + n + "e" + q);
            add("exactness-boundary", n + "e" + (q < 0 ? "-" : "+") + "000000" + Math.abs(q));
        }
        // Equivalent placements of a decimal point must not change exponent accounting.
        for (String digits : new String[]{"1", "125", "999999999999999", "9007199254740991", "9007199254740992", "9007199254740993"}) {
            for (int point = 0; point <= digits.length(); point++) for (int q : new int[]{-23,-22,-1,0,1,22,23}) {
                String value = digits.substring(0,point) + "." + digits.substring(point) + "e" + q;
                add("decimal-point-placement", value); add("decimal-point-placement", "-" + value);
            }
        }

        // Exact decimal midpoint, and one decimal quantum to either side. Construction
        // uses exact BigDecimal(double), not Double.toString's shortest approximation.
        long[] anchors = {0L, 1L, 2L, 0x000ffffffffffffeL, 0x000fffffffffffffL, 0x0010000000000000L,
                0x0010000000000001L, 0x3fefffffffffffffL, 0x3ff0000000000000L, 0x3ff0000000000001L,
                0x433ffffffffffffeL, 0x433fffffffffffffL, 0x4340000000000000L, 0x7feffffffffffffeL};
        for (long bits : anchors) {
            BigDecimal low = new BigDecimal(Double.longBitsToDouble(bits));
            BigDecimal high = new BigDecimal(Double.longBitsToDouble(bits + 1));
            BigDecimal mid = low.add(high).divide(BigDecimal.valueOf(2));
            BigDecimal quantum = BigDecimal.ONE.scaleByPowerOfTen(-mid.scale() - 3);
            BigDecimal[] probes = {mid.subtract(quantum), mid, mid.add(quantum)};
            long tie = (bits & 1L) == 0 ? bits : bits + 1;
            long[] expectedBits = {bits, tie, bits + 1};
            for (int i = 0; i < probes.length; i++) {
                // Adjacent positive IEEE-754 encodings are ordered. At an exact
                // midpoint the encoding with an even low bit wins (ties-to-even).
                // Negation adds only the sign bit, including negative zero.
                String value = probes[i].toPlainString();
                arithmeticExpected.put(value, expectedBits[i]);
                arithmeticExpected.put("-" + value, expectedBits[i] | Long.MIN_VALUE);
                add("halfway-and-neighbors", "-" + value);
            }
            for (BigDecimal v : new BigDecimal[]{low,mid.subtract(quantum),mid,mid.add(quantum),high}) {
                add("halfway-and-neighbors", v.toPlainString());
                add("halfway-and-neighbors", v.negate().toPlainString());
                add("halfway-and-neighbors", v.toEngineeringString());
            }
        }
        for (String s : new String[]{"2.2250738585072011e-308", "2.2250738585072012e-308", "2.2250738585072013e-308",
                "2.2250738585072014e-308", "4.9406564584124654e-324", "2.4703282292062327e-324",
                "2.4703282292062328e-324", "1.7976931348623157e308", "1.7976931348623158e308", "1.7976931348623159e308"}) {
            add("extreme-range", s); add("extreme-range", "-" + s);
        }

        Random random = new Random(SEED);
        for (int i = 0; i < RANDOM_CASES; i++) {
            long n = random.nextLong() & ((1L << 53) - 1);
            int q = random.nextInt(49) - 24;
            String sign = random.nextBoolean() ? "-" : "+";
            add("random-short-decimal", sign + n + "e" + q);
            long bits = random.nextLong();
            double d = Double.longBitsToDouble(bits);
            if (!Double.isNaN(d) && !Double.isInfinite(d)) {
                add("random-roundtrip", Double.toString(d));
                add("random-roundtrip", Double.toHexString(d));
            }
        }
        for (int count : new int[]{17,18,19,20,50,100,1000,10000}) {
            StringBuilder nines = new StringBuilder(); for (int i=0;i<count;i++) nines.append('9');
            add("long-fallback", nines.toString());
            add("long-fallback", "0." + nines + "e-22");
            add("long-fallback", "-" + nines + "e-" + count);
            add("long-fallback", "0." + nines + "e-22x");
            StringBuilder zeros = new StringBuilder(); for (int i=0;i<count;i++) zeros.append('0');
            add("long-fallback", "1e+" + zeros + "22");
            add("long-fallback", "1e-" + zeros + "22");
        }
    }

    public static void main(String[] args) throws Exception {
        Method[] original = methods(Class.forName("com.fasterxml.jackson.core.io.doubleparser.JavaDoubleParser"));
        String successorClass = args.length == 0 ? "org.kimble365.reader.re.numbers.DoubleParserRE" : args[0];
        Method[] successor = methods(Class.forName(successorClass));
        buildCorpus();
        for (Map.Entry<String, Set<String>> entry : corpus.entrySet()) {
            groupSizes.put(entry.getKey(), entry.getValue().size());
            for (String value : entry.getValue()) checkAll(entry.getKey(), value, original, successor);
        }
        // Bounds and null behavior is asserted independently of the textual JDK oracle.
        for (int[] slice : new int[][]{{0,0},{1,0},{-1,0},{0,-1},{2,0},{0,2},{Integer.MAX_VALUE,2}}) {
            Object[][] inputs = {{"1",slice[0],slice[1]}, {new char[]{'1'},slice[0],slice[1]}, {new byte[]{49},slice[0],slice[1]}};
            for (int i=0;i<3;i++) equal(invoke(original[i+3],inputs[i]),invoke(successor[i+3],inputs[i]),"bounds","slice","1");
        }
        for (int i=0;i<6;i++) {
            Object[] call = i<3 ? new Object[]{null} : new Object[]{null,0,0};
            equal(invoke(original[i],call),invoke(successor[i],call),"null","surface-"+i,"");
        }
        System.out.println("{\"cases\":"+cases+",\"checks\":"+checks+",\"failures\":"+failures
                +",\"oracle_disagreements\":"+oracleDisagreements+",\"seed\":"+SEED+",\"groups\":\""+groupSizes+"\"}");
        if (failures != 0 || oracleDisagreements != 0) throw new AssertionError("Double fast-path failures="+failures+", oracle disagreements="+oracleDisagreements);
    }
}
