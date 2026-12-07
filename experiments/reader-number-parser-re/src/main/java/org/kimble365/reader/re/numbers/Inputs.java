package org.kimble365.reader.re.numbers;

import java.nio.charset.StandardCharsets;

/** Input adaptation and observed boundary behavior. No upstream parser code. */
final class Inputs {
    private Inputs() {}
    static int size(Object value) {
        if (value instanceof char[]) return ((char[]) value).length;
        if (value instanceof byte[]) return ((byte[]) value).length;
        return ((CharSequence) value).length();
    }
    static char at(Object value, int index) {
        if (value instanceof char[]) return ((char[]) value)[index];
        if (value instanceof byte[]) return (char) (((byte[]) value)[index] & 255);
        return ((CharSequence) value).charAt(index);
    }
    static void bounds(Object value, int offset, int length) {
        int size = size(value);
        if (offset < 0 || length < 0 || offset > size - length) {
            throw new IllegalArgumentException("offset < 0 or length > str.length");
        }
    }
    static String text(Object value, int offset, int length, boolean strict) {
        if (strict) bounds(value, offset, length);
        // BigDecimal observes its source incrementally rather than prechecking bounds.
        int end = offset + length;
        if (!strict && (length <= 0 || end < offset)) return "";
        if (value instanceof String && offset >= 0 && length >= 0
                && offset <= ((String) value).length() - length) {
            return ((String) value).substring(offset, offset + length);
        }
        if (strict && value instanceof byte[]) return new String((byte[]) value, offset, length, StandardCharsets.ISO_8859_1);
        if (value instanceof char[]) {
            if (strict) return new String((char[]) value, offset, length);
        }
        StringBuilder text = new StringBuilder();
        for (int i = offset; i < end; i++) text.append(at(value, i));
        return text.toString();
    }
    static NumberFormatException syntax() { return new NumberFormatException("illegal syntax"); }
}
