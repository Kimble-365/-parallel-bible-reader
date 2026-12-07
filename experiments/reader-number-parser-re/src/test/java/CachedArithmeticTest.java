import java.lang.reflect.Array;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.math.BigDecimal;
import java.math.BigInteger;
import java.util.HashMap;
import java.util.Map;
import java.util.Random;

/** Independent integer/rational specification checks; Java 8 APIs only. */
public final class CachedArithmeticTest {
    private static final BigInteger FIVE = BigInteger.valueOf(5);
    private static final Map<Integer,BigDecimal> POW2 = new HashMap<Integer,BigDecimal>();
    private static final long SEED = 0x554e5349474e4544L;
    private static long checks, failures, multiplyCases, converterCases, hits, fallbacks, roundedCases;
    private static int reported;
    private static Method multiply, convert, round;

    private static BigInteger unsigned(long value) {
        BigInteger n = BigInteger.valueOf(value & Long.MAX_VALUE);
        return value < 0 ? n.setBit(63) : n;
    }
    private static String bits(double d) { return Long.toHexString(Double.doubleToRawLongBits(d)); }
    private static String bits(long d) { return Long.toHexString(d); }
    private static void equal(String expected, String actual, String context) {
        checks++;
        if (!expected.equals(actual)) {
            failures++;
            if (reported++ < 25) System.err.println("FAIL " + context + " expected=" + expected + " actual=" + actual);
        }
    }
    private static Method method(Class<?> type, String name, Class<?>... args) throws Exception {
        Method m = type.getDeclaredMethod(name, args); m.setAccessible(true); return m;
    }
    private static Object field(Class<?> type, String name) throws Exception {
        Field f = type.getDeclaredField(name); f.setAccessible(true); return f.get(null);
    }
    private static void multiplication(long a, long b) throws Exception {
        multiplyCases++;
        long expected = unsigned(a).multiply(unsigned(b)).shiftRight(64).longValue();
        long actual = (Long) multiply.invoke(null, a, b);
        equal(bits(expected), bits(actual), "unsignedMultiplyHigh(" + Long.toUnsignedString(a) + "," + Long.toUnsignedString(b) + ")");
    }
    private static void conversion(long n, int q) throws Exception {
        converterCases++;
        double expected = new BigDecimal(unsigned(n), -q).doubleValue();
        double actual = (Double) convert.invoke(null, n, q);
        if (Double.isNaN(actual)) fallbacks++;
        else {
            hits++;
            equal(bits(expected), bits(actual), "tryConvert(" + Long.toUnsignedString(n) + "," + q + ")");
        }
    }
    private static BigDecimal powerOfTwo(int scale) {
        BigDecimal value = POW2.get(scale);
        if (value == null) {
            value = scale >= 0 ? new BigDecimal(BigInteger.ONE.shiftLeft(scale))
                    : new BigDecimal(FIVE.pow(-scale), -scale);
            POW2.put(scale, value);
        }
        return value;
    }
    private static void rounding(BigInteger m, int scale) throws Exception {
        // Production contract: a nonzero normalized product has 64..128 bits.
        if (m.bitLength() < 64 || m.bitLength() > 128) return;
        roundedCases++;
        long hi = m.shiftRight(64).longValue(), lo = m.longValue();
        double expected = new BigDecimal(m).multiply(powerOfTwo(scale)).doubleValue();
        long actual = (Long) round.invoke(null, hi, lo, scale);
        equal(bits(expected), bits(actual), "roundedBits(M=" + m.toString(16) + ",scale=" + scale + ")");
    }
    private static void table(Class<?> table) throws Exception {
        int min = (Integer) field(table, "MIN"), max = (Integer) field(table, "MAX");
        long[] mantissas = (long[]) field(table, "MANTISSA");
        Object shifts = field(table, "SHIFT");
        equal("-342", Integer.toString(min), "table MIN");
        equal("308", Integer.toString(max), "table MAX");
        equal(Integer.toString(max-min+1), Integer.toString(mantissas.length), "mantissa length");
        equal(Integer.toString(max-min+1), Integer.toString(Array.getLength(shifts)), "shift length");
        for (int q = min; q <= max; q++) {
            int index = q-min, e = Array.getInt(shifts,index);
            BigInteger t = unsigned(mantissas[index]);
            BigInteger numerator = q >= 0 ? BigInteger.TEN.pow(q) : BigInteger.ONE;
            BigInteger denominator = q < 0 ? BigInteger.TEN.pow(-q) : BigInteger.ONE;
            if (e >= 0) denominator = denominator.shiftLeft(e);
            else numerator = numerator.shiftLeft(-e);
            BigInteger[] quotient = numerator.divideAndRemainder(denominator);
            equal("64", Integer.toString(t.bitLength()), "normalized table q=" + q);
            equal(quotient[0].toString(), t.toString(), "exact floor of cached power q=" + q);
            equal("true", Boolean.toString(numerator.compareTo(t.multiply(denominator)) >= 0), "table lower enclosure q=" + q);
            equal("true", Boolean.toString(numerator.compareTo(t.add(BigInteger.ONE).multiply(denominator)) < 0), "table upper enclosure q=" + q);
            equal(Boolean.toString(q >= 0 && q <= 27), Boolean.toString(quotient[1].signum() == 0), "table exact flag q=" + q);
        }
    }
    public static void main(String[] args) throws Exception {
        String pkg = args.length == 0 ? "org.kimble365.reader.re.numbers" : args[0];
        Class<?> arithmetic = Class.forName(pkg + ".DecimalBinary");
        multiply = method(arithmetic, "unsignedMultiplyHigh", long.class, long.class);
        convert = method(arithmetic, "tryConvert", long.class, int.class);
        round = method(arithmetic, "roundedBits", long.class, long.class, int.class);
        long start = System.nanoTime();
        table(Class.forName(pkg + ".CachedPowers"));
        long[] edges = {0,1,2,3,0x7fffffffL,0x80000000L,0xffffffffL,0x100000000L,0x100000001L,
                0xffffffff00000000L,Long.MAX_VALUE-1,Long.MAX_VALUE,Long.MIN_VALUE,Long.MIN_VALUE+1,-2,-1,
                1000000000000000000L,1000000000000000080L,Long.parseUnsignedLong("9999999999999999999")};
        for (long a : edges) for (long b : edges) multiplication(a,b);
        Random r = new Random(SEED);
        for (int i = 0; i < 50000; i++) multiplication(r.nextLong(),r.nextLong());
        for (int q = -400; q <= 400; q++) for (long n : edges) conversion(n,q);
        for (int i = 0; i < 12000; i++) conversion(r.nextLong(),r.nextInt(801)-400);

        // Every possible product bit length, with range/precision boundaries.
        for (int b = 64; b <= 128; b++) {
            BigInteger lower = BigInteger.ONE.shiftLeft(b-1), upper = BigInteger.ONE.shiftLeft(b).subtract(BigInteger.ONE);
            BigInteger random = new BigInteger(b,r).setBit(b-1);
            for (BigInteger m : new BigInteger[]{lower,lower.add(BigInteger.ONE),upper,random}) {
                for (int exponent : new int[]{-1100,-1076,-1075,-1074,-1073,-1023,-1022,-1021,-1,0,1,1022,1023,1024,1100}) {
                    rounding(m,exponent-b+1);
                }
                for (int scale : new int[]{-1204,-1203,-1202,-1201,-1139,-1138,-1137,-1075,-1074,-1073,-1023,0,1023}) rounding(m,scale);
            }
            // Normal ties on both sides, with alternating even/odd retained bits.
            int shift = b-53;
            for (long retained : new long[]{1L<<52,(1L<<52)+1,(1L<<53)-2,(1L<<53)-1}) {
                BigInteger mid = BigInteger.valueOf(retained).shiftLeft(shift).add(BigInteger.ONE.shiftLeft(shift-1));
                for (int delta : new int[]{-1,0,1}) for (int exponent : new int[]{-1022,-1,0,1023}) {
                    rounding(mid.add(BigInteger.valueOf(delta)),exponent-b+1);
                }
            }
        }
        // Subnormal ties with shifts exactly at/beside a 64-bit limb boundary,
        // whole-product shifts128 and >128, and carry into minimum normal.
        for (int shift : new int[]{63,64,65,126,127,128,129}) {
            for (long retained : new long[]{0,1,2,3,(1L<<52)-1,1L<<52}) {
                BigInteger mid = BigInteger.valueOf(retained).shiftLeft(shift).add(BigInteger.ONE.shiftLeft(shift-1));
                for (int delta : new int[]{-1,0,1}) rounding(mid.add(BigInteger.valueOf(delta)),-1074-shift);
            }
        }
        System.out.println("{\"checks\":"+checks+",\"failures\":"+failures+",\"multiply_cases\":"+multiplyCases
                +",\"converter_cases\":"+converterCases+",\"converter_hits\":"+hits+",\"converter_fallbacks\":"+fallbacks
                +",\"rounded_cases\":"+roundedCases+",\"table_entries\":651,\"seed\":"+SEED
                +",\"elapsed_seconds\":"+((System.nanoTime()-start)/1e9)+"}");
        if (failures != 0) throw new AssertionError("Cached arithmetic failures="+failures);
        if (hits == 0 || fallbacks == 0) throw new AssertionError("Converter must exercise both certification and fallback");
    }
}
