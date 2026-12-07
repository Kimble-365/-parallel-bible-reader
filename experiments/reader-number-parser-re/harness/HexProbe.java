import java.lang.reflect.*;public class HexProbe {
 public static void main(String[] args)throws Exception{
 Class<?> c=Class.forName("com.fasterxml.jackson.core.io.doubleparser.JavaBigIntegerParser");
 for(Class<?> type:new Class<?>[]{CharSequence.class,char[].class,byte[].class}){
 Method m=c.getMethod("parseBigInteger",type,int.class);
 for(String s:new String[]{"g","g0","0g","gg","1.2","1.20","1.2050906","1_2","1234567.","123456.7","12345.67","1234.567","123.4567","12.34567","1.234567",".1234567","12345678.","123456789.","--1","+-1","+","-"}){
 Object in=type==CharSequence.class?s:type==char[].class?s.toCharArray():s.getBytes(java.nio.charset.StandardCharsets.ISO_8859_1);
 try{System.out.println(type.getSimpleName()+" "+s+" => "+((java.math.BigInteger)m.invoke(null,in,16)).toString(16));}catch(InvocationTargetException e){System.out.println(type.getSimpleName()+" "+s+" => "+e.getCause().getClass().getSimpleName());}
 }
 }
 }
}
