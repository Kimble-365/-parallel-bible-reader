package org.kimble365.reader.re.numbers;

import java.math.BigDecimal;
import java.math.BigInteger;

/** New compatibility layer using the Java runtime's numeric conversion. */
final class Numbers {
    private Numbers() {}
    static double doubleValue(Object value, int offset, int length) {
        Inputs.bounds(value, offset, length);
        double fast = DoubleFast.tryParse(value, offset, length);
        if (fast == fast) return fast;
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
        validateDecimal(text);
        try { return new BigDecimal(text); }
        catch (NumberFormatException e) { throw new NumberFormatException("value exceeds limits"); }
    }
    /** ASCII grammar and exponent bound in one pass, without Matcher/BigInteger allocation. */
    private static void validateDecimal(String text) {
        int n = text.length(), i = 0, digits = 0;
        if (i < n && (text.charAt(i) == '+' || text.charAt(i) == '-')) i++;
        while (i < n && text.charAt(i) >= '0' && text.charAt(i) <= '9') { i++; digits++; }
        if (i < n && text.charAt(i) == '.') {
            i++;
            while (i < n && text.charAt(i) >= '0' && text.charAt(i) <= '9') { i++; digits++; }
        }
        if (digits == 0) throw Inputs.syntax();
        boolean overflow = false;
        if (i < n && (text.charAt(i) == 'e' || text.charAt(i) == 'E')) {
            i++;
            if (i < n && (text.charAt(i) == '+' || text.charAt(i) == '-')) i++;
            int start = i, exponent = 0;
            while (i < n && text.charAt(i) >= '0' && text.charAt(i) <= '9') {
                int digit = text.charAt(i++) - '0';
                if (exponent > (Integer.MAX_VALUE - digit) / 10) overflow = true;
                else if (!overflow) exponent = exponent * 10 + digit;
            }
            if (i == start) throw Inputs.syntax();
        }
        // Syntax wins over an earlier overflow, matching the original regex gate.
        if (i != n) throw Inputs.syntax();
        if (overflow) throw new NumberFormatException("value exceeds limits");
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
