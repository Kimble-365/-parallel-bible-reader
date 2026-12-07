package org.kimble365.reader.re.numbers;

import java.math.BigDecimal;
import java.math.BigInteger;
import java.util.regex.Pattern;

/** New compatibility layer using the Java runtime's numeric conversion. */
final class Numbers {
    private static final Pattern DECIMAL = Pattern.compile("[+-]?(?:[0-9]+(?:\\.[0-9]*)?|\\.[0-9]+)(?:[eE][+-]?[0-9]+)?");
    private Numbers() {}
    static double doubleValue(Object value, int offset, int length) {
        String text = Inputs.text(value, offset, length, true);
        try { return Double.parseDouble(text); }
        catch (NumberFormatException e) { throw Inputs.syntax(); }
    }
    static float floatValue(Object value, int offset, int length) {
        String text = Inputs.text(value, offset, length, true);
        try { return Float.parseFloat(text); }
        catch (NumberFormatException e) { throw Inputs.syntax(); }
    }
    static BigDecimal decimalValue(Object value, int offset, int length) {
        String text = Inputs.text(value, offset, length, false);
        if (!DECIMAL.matcher(text).matches()) throw Inputs.syntax();
        int exponentAt = Math.max(text.indexOf('e'), text.indexOf('E'));
        if (exponentAt >= 0) {
            String exponent = text.substring(exponentAt + 1);
            BigInteger magnitude = new BigInteger(exponent).abs();
            if (magnitude.compareTo(BigInteger.valueOf(Integer.MAX_VALUE)) > 0) {
                throw new NumberFormatException("value exceeds limits");
            }
        }
        try { return new BigDecimal(text); }
        catch (NumberFormatException e) { throw new NumberFormatException("value exceeds limits"); }
    }
    static BigInteger integerValue(Object value, int offset, int length, int radix) {
        Inputs.bounds(value, offset, length);
        char first = Inputs.at(value, offset); // preserves observed empty-input exception shape
        if (length == 0 && (radix == 10 || radix == 16) && first != '+' && first != '-') return BigInteger.ZERO;
        String text = Inputs.text(value, offset, length, true);
        if (text.equals("+") || text.equals("-")) throw Inputs.syntax();
        if (radix == 10 || radix == 16) {
            int start = text.startsWith("+") || text.startsWith("-") ? 1 : 0;
            if (start == text.length()) throw Inputs.syntax();
            for (int i = start; i < text.length(); i++) {
                char c = text.charAt(i);
                if (radix == 16 && value instanceof char[] && c > 255 && i == start && ((text.length() - start) & 1) == 1) {
                    throw new ArrayIndexOutOfBoundsException("Index " + (int)c + " out of bounds for length 256");
                }
                boolean digit = c >= '0' && c <= '9';
                boolean hex = radix == 16 && ((c >= 'a' && c <= 'f') || (c >= 'A' && c <= 'F'));
                if (!digit && !hex) throw Inputs.syntax();
            }
        }
        if (radix != 10 && radix != 16 && value instanceof CharSequence) {
            // Observed legacy CharSequence fallback treats length as an end index.
            // Kept explicitly for compatibility; see the documented API limitation.
            text = ((CharSequence) value).subSequence(offset, length).toString();
        }
        return new BigInteger(text, radix);
    }
}
