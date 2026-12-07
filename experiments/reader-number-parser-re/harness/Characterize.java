import java.lang.reflect.*;
import java.nio.charset.StandardCharsets;
import java.util.Base64;
public class Characterize {
 static String out(Object x) {
  if (x instanceof Double) return "bits:"+Long.toHexString(Double.doubleToRawLongBits((Double)x));
  if (x instanceof Float) return "bits:"+Integer.toHexString(Float.floatToRawIntBits((Float)x));
  return x.toString();
 }
 public static void main(String[] args) throws Exception {
  String[] names={"Double","Float","BigDecimal","BigInteger"};
  String[] inputs={"","0","-0","+0"," 1 ","\t1\n","NaN","+NaN","-NaN","Infinity","+Infinity","-Infinity","1f","1d","0x1.8p1","1_000","١","１２","1\u0000","\u00001","1e2147483648","0e2147483648","1e-2147483648","0e-2147483648","-1.234567890123456789e-200","ff","+ff","-ff"};
  for(String name:names) {
   Class<?> cls=Class.forName("com.fasterxml.jackson.core.io.doubleparser.Java"+name+"Parser");
   Method m=cls.getMethod("parse"+name,CharSequence.class);
   for(String s:inputs) {
    try {System.out.println(name+"\t"+Base64.getEncoder().encodeToString(s.getBytes(StandardCharsets.UTF_8))+"\tOK\t"+out(m.invoke(null,s)));}
    catch(InvocationTargetException e){Throwable t=e.getCause();System.out.println(name+"\t"+Base64.getEncoder().encodeToString(s.getBytes(StandardCharsets.UTF_8))+"\tERR\t"+t.getClass().getName()+":"+t.getMessage());}
   }
   m=cls.getMethod("parse"+name,CharSequence.class,int.class,int.class);
   for(int[] slice:new int[][]{{-1,1},{0,-1},{2,0},{1,1},{0,2},{Integer.MAX_VALUE,2}}) {
    try {System.out.println(name+" slice "+java.util.Arrays.toString(slice)+" OK "+out(m.invoke(null,"1",slice[0],slice[1])));}
    catch(InvocationTargetException e){System.out.println(name+" slice "+java.util.Arrays.toString(slice)+" ERR "+e.getCause().getClass().getName()+":"+e.getCause().getMessage());}
   }
  }
  Class<?> c=Class.forName("com.fasterxml.jackson.core.io.doubleparser.JavaBigIntegerParser");Method m=c.getMethod("parseBigInteger",CharSequence.class,int.class);
  for(int radix:new int[]{-1,0,1,2,8,10,16,36,37})for(String s:new String[]{"10","ff","١",""}){
   try{System.out.println("radix "+radix+" "+s+" OK "+m.invoke(null,s,radix));}catch(InvocationTargetException e){System.out.println("radix "+radix+" "+s+" ERR "+e.getCause().getClass().getName()+":"+e.getCause().getMessage());}
  }
 }
}
