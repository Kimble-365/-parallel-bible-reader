import java.lang.reflect.*;public class HexMap {
 public static void main(String[] args)throws Exception{Method m=Class.forName("com.fasterxml.jackson.core.io.doubleparser.JavaBigIntegerParser").getMethod("parseBigInteger",CharSequence.class,int.class);for(int pos=0;pos<8;pos++)for(int c=0;c<256;c++){char[] s="11111111".toCharArray();s[pos]=(char)c;try{Object r=m.invoke(null,new String(s),16);System.out.println(pos+"\t"+c+"\t"+((java.math.BigInteger)r).toString(16));}catch(InvocationTargetException e){}}}
}
