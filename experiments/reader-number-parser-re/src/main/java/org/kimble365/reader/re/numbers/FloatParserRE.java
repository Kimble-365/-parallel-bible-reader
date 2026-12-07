package org.kimble365.reader.re.numbers;

/** Renamed RE successor facade; see spec and original-notice provenance. */
public final class FloatParserRE {
    private FloatParserRE() {}
    public static float parseFloat(CharSequence value) {
        return Numbers.floatValue(value, 0, value.length());
    }
    public static float parseFloat(CharSequence value, int offset, int length) {
        return Numbers.floatValue(value, offset, length);
    }
    public static float parseFloat(char[] value) {
        return Numbers.floatValue(value, 0, value.length);
    }
    public static float parseFloat(char[] value, int offset, int length) {
        return Numbers.floatValue(value, offset, length);
    }
    public static float parseFloat(byte[] value) {
        return Numbers.floatValue(value, 0, value.length);
    }
    public static float parseFloat(byte[] value, int offset, int length) {
        return Numbers.floatValue(value, offset, length);
    }
}
