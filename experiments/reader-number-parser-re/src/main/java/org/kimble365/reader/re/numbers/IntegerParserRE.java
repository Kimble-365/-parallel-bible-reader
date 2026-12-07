package org.kimble365.reader.re.numbers;

/** Renamed RE successor facade; see spec and original-notice provenance. */
public final class IntegerParserRE {
    private IntegerParserRE() {}
    public static java.math.BigInteger parseBigInteger(CharSequence value) {
        return Numbers.integerValue(value, 0, value.length(), 10);
    }
    public static java.math.BigInteger parseBigInteger(CharSequence value, int offset, int length) {
        return Numbers.integerValue(value, offset, length, 10);
    }
    public static java.math.BigInteger parseBigInteger(CharSequence value, int radix) {
        return Numbers.integerValue(value, 0, value.length(), radix);
    }
    public static java.math.BigInteger parseBigInteger(CharSequence value, int offset, int length, int radix) {
        return Numbers.integerValue(value, offset, length, radix);
    }
    public static java.math.BigInteger parseBigInteger(char[] value) {
        return Numbers.integerValue(value, 0, value.length, 10);
    }
    public static java.math.BigInteger parseBigInteger(char[] value, int offset, int length) {
        return Numbers.integerValue(value, offset, length, 10);
    }
    public static java.math.BigInteger parseBigInteger(char[] value, int radix) {
        return Numbers.integerValue(value, 0, value.length, radix);
    }
    public static java.math.BigInteger parseBigInteger(char[] value, int offset, int length, int radix) {
        return Numbers.integerValue(value, offset, length, radix);
    }
    public static java.math.BigInteger parseBigInteger(byte[] value) {
        return Numbers.integerValue(value, 0, value.length, 10);
    }
    public static java.math.BigInteger parseBigInteger(byte[] value, int offset, int length) {
        return Numbers.integerValue(value, offset, length, 10);
    }
    public static java.math.BigInteger parseBigInteger(byte[] value, int radix) {
        return Numbers.integerValue(value, 0, value.length, radix);
    }
    public static java.math.BigInteger parseBigInteger(byte[] value, int offset, int length, int radix) {
        return Numbers.integerValue(value, offset, length, radix);
    }
}
