package org.kimble365.reader.re.numbers;

/** Renamed RE successor facade; see spec and original-notice provenance. */
public final class DoubleParserRE {
    private DoubleParserRE() {}
    public static double parseDouble(CharSequence value) {
        return Numbers.doubleValue(value, 0, value.length());
    }
    public static double parseDouble(CharSequence value, int offset, int length) {
        return Numbers.doubleValue(value, offset, length);
    }
    public static double parseDouble(char[] value) {
        return Numbers.doubleValue(value, 0, value.length);
    }
    public static double parseDouble(char[] value, int offset, int length) {
        return Numbers.doubleValue(value, offset, length);
    }
    public static double parseDouble(byte[] value) {
        return Numbers.doubleValue(value, 0, value.length);
    }
    public static double parseDouble(byte[] value, int offset, int length) {
        return Numbers.doubleValue(value, offset, length);
    }
}
