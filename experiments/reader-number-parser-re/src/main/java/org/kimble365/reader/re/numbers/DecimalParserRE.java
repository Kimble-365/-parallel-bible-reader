package org.kimble365.reader.re.numbers;

/** Renamed RE successor facade; see spec and original-notice provenance. */
public final class DecimalParserRE {
    private DecimalParserRE() {}
    public static java.math.BigDecimal parseBigDecimal(CharSequence value) {
        return Numbers.decimalValue(value, 0, value.length());
    }
    public static java.math.BigDecimal parseBigDecimal(CharSequence value, int offset, int length) {
        return Numbers.decimalValue(value, offset, length);
    }
    public static java.math.BigDecimal parseBigDecimal(char[] value) {
        return Numbers.decimalValue(value, 0, value.length);
    }
    public static java.math.BigDecimal parseBigDecimal(char[] value, int offset, int length) {
        return Numbers.decimalValue(value, offset, length);
    }
    public static java.math.BigDecimal parseBigDecimal(byte[] value) {
        return Numbers.decimalValue(value, 0, value.length);
    }
    public static java.math.BigDecimal parseBigDecimal(byte[] value, int offset, int length) {
        return Numbers.decimalValue(value, offset, length);
    }
}
