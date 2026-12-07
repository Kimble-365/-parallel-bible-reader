package benchmark;

import java.util.concurrent.TimeUnit;
import org.openjdk.jmh.annotations.*;

/** Rotating, runtime-populated inputs; setup validates fixtures outside timing. */
@State(Scope.Thread)
@BenchmarkMode(Mode.AverageTime)
@OutputTimeUnit(TimeUnit.NANOSECONDS)
@Warmup(iterations = 3, time = 1)
@Measurement(iterations = 5, time = 1)
@Fork(2)
public class LongNumberBenchmark {
    @Param({"baseline", "previous", "optimized", "original"})
    public String implementation;
    @Param({"short", "mixed", "hard", "long", "thousand"})
    public String workload;
    private String[] values;
    private char[][] chars;
    private int cursor;
    interface D { double parse(String value); }
    interface C { double parse(char[] value); }
    private D doubles;
    private C characters;

    private static String fill(String pattern, int length) {
        StringBuilder text = new StringBuilder(length);
        for (int i = 0; i < length; i++) text.append(pattern.charAt(i % pattern.length()));
        return text.toString();
    }

    public static String[] fixtures(String name) {
        if (name.equals("short")) return new String[]{
            "0", "1", "42", "-17", "123.456", "3.14159265358979", "-0.125", "1e10"};
        if (name.equals("mixed")) return new String[]{
            "123.456", "-0.00000000125", "1.234567890123456789e12", "0",
            "9.99999999999999999999999e-80", "-42.5000", "3141592653589793.2384626", "2.2250738585072014e-308"};
        if (name.equals("hard")) return new String[]{
            "1.7976931348623157e308", "4.9406564584124654e-324", "9007199254740993",
            "1.00000000000000011102230246251565404236316680908203125",
            "0x1.fffffffffffffp1023", "NaN", "  -12.345  ", "2.2250738585072014e-308"};
        if (name.equals("long")) return new String[]{
            "12345678901234567890", "-1234567890123456789012345",
            "3.14159265358979323846264338327950288419716939937510",
            fill("1234567890", 80) + "e-60", fill("9", 40) + "e120",
            "1" + fill("0", 78) + "1e-280", fill("22250738585072014", 67) + "e-330",
            "-" + fill("2718281828459045", 64) + "e100"};
        if (name.equals("thousand")) {
            // Exact midpoint between 1.0 and nextUp(1.0), padded to 1000 digits.
            String midpoint = "100000000000000011102230246251565404236316680908203125";
            return new String[]{
                fill("1234567890", 1000) + "e-999",
                "-" + fill("9876543210", 1000) + "e-999",
                midpoint + fill("0", 1000 - midpoint.length()) + "e-999",
                midpoint + fill("0", 999 - midpoint.length()) + "1e-999",
                fill("22250738585072014", 1000) + "e-1307",
                fill("49406564584124654", 1000) + "e-1323",
                fill("17976931348623157", 1000) + "e-691",
                fill("9", 1000) + "e-691"};
        }
        throw new IllegalArgumentException("Unknown workload: " + name);
    }

    @Setup
    public void setup() {
        values = fixtures(workload);
        if (values.length != 8) throw new IllegalStateException("Expected eight rotating fixtures");
        chars = new char[values.length][];
        for (int i = 0; i < values.length; i++) chars[i] = values[i].toCharArray();
        if (implementation.equals("baseline")) {
            doubles = benchmark.baseline.DoubleParserRE::parseDouble;
            characters = benchmark.baseline.DoubleParserRE::parseDouble;
        } else if (implementation.equals("previous")) {
            doubles = benchmark.previous.DoubleParserRE::parseDouble;
            characters = benchmark.previous.DoubleParserRE::parseDouble;
        } else if (implementation.equals("optimized")) {
            doubles = org.kimble365.reader.re.numbers.DoubleParserRE::parseDouble;
            characters = org.kimble365.reader.re.numbers.DoubleParserRE::parseDouble;
        } else if (implementation.equals("original")) {
            doubles = com.fasterxml.jackson.core.io.doubleparser.JavaDoubleParser::parseDouble;
            characters = com.fasterxml.jackson.core.io.doubleparser.JavaDoubleParser::parseDouble;
        } else throw new IllegalArgumentException("Unknown implementation: " + implementation);
        for (int i = 0; i < values.length; i++) {
            long expected = Double.doubleToRawLongBits(Double.parseDouble(values[i]));
            if (Double.doubleToRawLongBits(doubles.parse(values[i])) != expected
                    || Double.doubleToRawLongBits(characters.parse(chars[i])) != expected) {
                throw new IllegalStateException("Fixture bits disagree: " + implementation + "/" + workload + "/" + i);
            }
        }
    }

    @Benchmark public double strings() { return doubles.parse(values[(cursor++) & 7]); }
    @Benchmark public double characters() { return characters.parse(chars[(cursor++) & 7]); }
}
